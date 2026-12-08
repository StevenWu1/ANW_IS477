import pandas as pd

# Creates the fully cleaned merged dataset
def dataset():
    # import data
    bus = pd.read_csv("../Data/Bus_Routes.csv", low_memory = False)
    l_station = pd.read_csv("../Data/L_Stations.csv")

    # TMAX	Maximum temperature
    # TMIN	Minimum temperature
    # TOBS	Temperature at the time of observation
    temp = pd.read_csv("../Data/Temperature.csv")
    temp = temp.drop(columns = ['TMAX_ATTRIBUTES', 'TMIN_ATTRIBUTES', 'TOBS_ATTRIBUTES'])
    temp.head()

    # PRCP	Precipitation
    # SNOW	Snowfall
    # SNWD	Snow depth
    water = pd.read_csv("../Data/Water.csv")
    water = water.drop(columns=['DAPR', 'DAPR_ATTRIBUTES', 'MDPR', 'MDPR_ATTRIBUTES', 'PRCP_ATTRIBUTES', 'SNOW_ATTRIBUTES', 'SNWD_ATTRIBUTES', 'WESD', 'WESD_ATTRIBUTES', 'WESF', 'WESF_ATTRIBUTES'])
    water = water.fillna(0)
    water.head()

    # TMAX	Maximum temperature
    # TMIN	Minimum temperature
    # TOBS	Temperature at the time of observation
    # PRCP	Precipitation
    # SNOW	Snowfall
    # SNWD	Snow depth
    weather = pd.merge(left = temp, right = water, how = "inner", on = "DATE", suffixes = ('_temp', '_water'))
    weather.head()

    def clean_transit(df, mode, id_col, name_col=None) -> pd.DataFrame:
        out = df.copy()
        out["date"] = pd.to_datetime(out["date"], format="%m/%d/%Y")
        out["rides"] = out["rides"].astype(str).str.replace(",", "").astype(int)   # "6,217" -> 6217
        out["mode"] = mode
        out["entity_id"] = out[id_col].astype(str)
        out["entity_name"] = out[name_col] if name_col else out[id_col].astype(str)
        return out[["mode", "entity_id", "entity_name", "date", "daytype", "rides"]]

    bus_c = clean_transit(bus, "bus", "route")
    l_c   = clean_transit(l_station, "L", "station_id", "stationname")

    # station 40140 appears under two names (Skokie / Dempster-Skokie) keep the most recent name
    latest_name = l_c.sort_values("date").groupby("entity_id")["entity_name"].last()
    l_c["entity_name"] = l_c["entity_id"].map(latest_name)

    # 618 L rows are duplicated station/date pairs with slightly different counts (all 2011), average them
    l_c = (l_c.groupby(["mode", "entity_id", "entity_name", "date", "daytype"], as_index=False)["rides"]
            .mean())

    # merge bus and L data into a single dataframe
    transit = pd.concat([bus_c, l_c], ignore_index=True)
    transit["year"]  = transit["date"].dt.year
    transit["month"] = transit["date"].dt.month
    transit["dow"]   = transit["date"].dt.day_name()
    transit["daytype"] = transit["daytype"].map({"W": "Weekday", "A": "Saturday", "U": "Sunday/Holiday"})

    # THIS MERGING KEEPS THE STATION IDENTITY, SO YOU CAN TELL THE TWO ROWS APART
    weather_merge = weather.copy()
    weather_merge["DATE"] = pd.to_datetime(weather_merge["DATE"])

    # Keep the station identity so you can tell the two rows apart
    weather_merge = weather_merge.rename(columns={
        "NAME_temp": "temp_station",
        "LATITUDE_temp": "temp_lat",
        "LONGITUDE_temp": "temp_lon",
    })[["DATE", "temp_station", "temp_lat", "temp_lon", "TMAX", "TMIN", "TOBS", "PRCP", "SNOW", "SNWD"]]

    transit_weather = transit.merge(
        weather_merge,
        how="inner",
        left_on="date",
        right_on="DATE",
        validate="many_to_many",   # most dates have 2 weather rows, so each transit row repeats
    ).drop(columns="DATE")

    # THIS MERGE MERGES THE STATION IDENTITY, FOR MAPPING PURPOSES SO THAT THERE ARE NO REPEATS
    weather_daily = (weather.assign(DATE=pd.to_datetime(weather["DATE"]))
                            .groupby("DATE", as_index=False)
                            .agg(TMAX=("TMAX", "mean"), TMIN=("TMIN", "mean"), TOBS=("TOBS", "mean"),
                                PRCP=("PRCP", "first"), SNOW=("SNOW", "first"), SNWD=("SNWD", "first")))

    transit_weather_merged = transit.merge(weather_daily, how="inner", left_on="date", right_on="DATE",
                                    validate="many_to_one").drop(columns="DATE")
    
    return transit_weather_merged