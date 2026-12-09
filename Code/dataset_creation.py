from pathlib import Path
import pandas as pd
DATA_DIR = Path(__file__).resolve().parent.parent / "Data"

# Creates the fully cleaned merged dataset
def dataset():
    # import data
    bus = pd.read_csv(DATA_DIR / "Bus_Routes.csv", low_memory = False)
    l_station = pd.read_csv(DATA_DIR / "L_Stations.csv")

    # TMAX	Maximum temperature
    # TMIN	Minimum temperature
    # TOBS	Temperature at the time of observation
    # Keep only Chicago Northerly Island (USC00111550); Park Ridge rows in Temperature.csv are all NaN
    temp = pd.read_csv(DATA_DIR / "Temperature.csv")
    temp = temp[temp["STATION"] == "USC00111550"].drop(
        columns=["TMAX_ATTRIBUTES", "TMIN_ATTRIBUTES", "TOBS_ATTRIBUTES"]
    )
    temp["DATE"] = pd.to_datetime(temp["DATE"])
    temp = temp.set_index("DATE").sort_index()
    full_temp_idx = pd.date_range(temp.index.min(), temp.index.max(), freq="D")
    temp = temp.reindex(full_temp_idx)
    for col in ["TMAX", "TMIN", "TOBS"]:
        neighbors = pd.concat(
            [temp[col].shift(2), temp[col].shift(1), temp[col].shift(-1), temp[col].shift(-2)],
            axis=1,
        )
        temp[col] = temp[col].fillna(neighbors.mean(axis=1))
    temp = temp.reset_index().rename(columns={"index": "DATE"})

    # PRCP	Precipitation
    # SNOW	Snowfall
    # SNWD	Snow depth
    water = pd.read_csv(DATA_DIR / "Water.csv")
    water["is_multiday_prcp"] = water["DAPR"].notna() | water["MDPR"].notna()
    water = water.drop(
        columns=[
            "DAPR", "DAPR_ATTRIBUTES", "MDPR", "MDPR_ATTRIBUTES",
            "PRCP_ATTRIBUTES", "SNOW_ATTRIBUTES", "SNWD_ATTRIBUTES",
            "WESD", "WESD_ATTRIBUTES", "WESF", "WESF_ATTRIBUTES",
        ]
    )
    water["DATE"] = pd.to_datetime(water["DATE"])
    water["SNOW"] = water["SNOW"].fillna(0)
    water["SNWD"] = water["SNWD"].fillna(0)
    water.loc[~water["is_multiday_prcp"], "PRCP"] = water.loc[~water["is_multiday_prcp"], "PRCP"].fillna(0)

    # TMAX	Maximum temperature
    # TMIN	Minimum temperature
    # TOBS	Temperature at the time of observation
    # TMEAN (Maximum Temperature + Minimum Temperature) / 2
    # PRCP	Precipitation
    # SNOW	Snowfall
    # SNWD	Snow depth
    weather = pd.merge(left=temp, right=water, how="inner", on="DATE", suffixes=("_temp", "_water"))
    weather["TMEAN"] = (weather["TMAX"] + weather["TMIN"]) / 2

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
    transit["rides"] = transit["rides"].round().astype(int)
    transit["is_zero_rides"] = transit["rides"] == 0
    transit["year"]  = transit["date"].dt.year
    transit["month"] = transit["date"].dt.month
    transit["dow"]   = transit["date"].dt.day_name()
    transit["daytype"] = transit["daytype"].map({"W": "Weekday", "A": "Saturday", "U": "Sunday/Holiday"})
    transit.loc[(transit["daytype"] == "Sunday/Holiday") & (transit["dow"] == "Sunday"), "daytype"] = "Sunday"
    transit.loc[(transit["daytype"] == "Sunday/Holiday") & (transit["dow"] != "Sunday"), "daytype"] = "Holiday"

    weather_daily = weather[
        ["DATE", "TMAX", "TMIN", "TOBS", "TMEAN", "PRCP", "SNOW", "SNWD", "is_multiday_prcp"]
    ]

    transit_weather_merged = transit.merge(
        weather_daily, how="inner", left_on="date", right_on="DATE", validate="many_to_one"
    ).drop(columns="DATE")

    return transit_weather_merged