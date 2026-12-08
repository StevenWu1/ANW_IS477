# Analyzing the Patterns between Weather and Public Transportation Ridership

Contributors: 

* Steven Wu
* Gabe Ruiz Camargo
* Sree Datla
* Brandon Gacek

## Summary (Sree)

[500-600 words] Description of your project, motivation, research question(s), and any findings.

## Data Profile

The data used for the study comes from four datasets from two sources, all in the format of comma-separated values (CSV). The detailed description of all columns and the metadata file are available in [DataDict.md](DataDict.md) and [metadata.json](metadata.json), respectively.

### CTA Bus Route, Daily Ridership

File: [Data/Bus_Routes.csv](Data/Bus_Routes.csv)

Source: https://data.cityofchicago.org/Transportation/CTA-Ridership-Bus-Routes-Daily-Totals-by-Route/jyb9-n7fm

This data includes total CTA bus rides per route on each day and has one row per route per day. It comprises 1,124,170 rows covering data from 188 bus routes and 9,374 days ranging from January 1, 2001 to August 31, 2026. The dataset consists of four columns, i.e. route, date, day type, and rides. Route is stored as text because certain route numbers, such as '49B', include letters. For day type, 'W' represents weekday (business day), 'A' denotes Saturday, while 'U' corresponds to Sunday or public holidays. The number of rides is recorded as text with the use of commas, and therefore needs to be converted to integers before analysis.

This is one of the two ridership measures for us. Since every row has a date, we can merge it with the weather data by date and see how the level of ridership for buses relates to temperature, precipitation, and snowfall.

### CTA L Station Entries by Day

File: L_Stations.csv

Source: https://data.cityofchicago.org/Transportation/CTA-Ridership-L-Station-Entries-Daily-Totals/5neh-572f

This data includes the number of people entering each L station on each day, with all turnstiles at a station added together. There are 1,337,855 rows here covering 149 different station names and the same set of dates (9,374 total). The columns include "station_id", "stationname", "date", "daytype", and "rides". The "rides" column has commas in it, as does the bus data. The dataset does not have missing values. However, there are 15,677 rows in this data file where the number of "rides" recorded for that particular station on that date was zero.

This dataset counts individuals entering a station rather than individuals using one of its lines. Therefore, if one individual entered a station where multiple lines operate, such as Belmont, we cannot determine which line the individual used, i.e., Red Line, Brown Line, or Purple Line. The file shares its date and daytype columns with the bus data file, meaning we can analyze how weather affects both public transport options.

### NOAA Temperature Data (Chicago Northerly Island)

File: [Data/Temperature.csv](Data/Temperature.csv)

Source: https://www.ncdc.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND:USC00111550/detail

The dataset features a range of daily temperatures. While we accessed the data for the Chicago Northerly Island station (station code: USC00111550), the file also has some rows from another station. The file contains 12,059 rows, of which 7,563 were collected from Northerly Island, between June 1, 2005 and October 18, 2026. The other 4,496 came from Park Ridge station (US1ILCK0192), which is not a temperature-monitoring station, so all of its rows are blank for all the columns where a temperature reading is recorded. The columns we have used from this data set are DATE, TMAX (maximum temperature), TMIN (minimum temperature), and TOBS (temperature at the time of the reading).

Temperature is one of the main weather variables we are considering for our research questions, since we want to see how warm or cold days influence ridership.

### NOAA Precipitation and Snow (Park Ridge)

File: [Data/Water.csv](Data/Water.csv)

Source: https://www.ncdc.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND:US1ILCK0192/detail

The above data file provides daily precipitation and snowfall data for the Park Ridge station. The data consists of 4,495 rows from August 31, 2011 to October 17, 2026. The file is comprised of the variables DATE, PRCP (precipitation), SNOW (snowfall), and SNWD (snow depth on the ground). We omitted DAPR, MDPR, WESD, WESF and all flag variables in order to focus only on relevant variables for the purpose of answering the research questions.

This covers the precipitation and snow part of our research questions. The Park Ridge station is approximately 17 miles from Northerly Island, so the temperature and precipitation for a given day are not measured at the same place.

### How the datasets connect

All four datasets have in common a date, and we joined the Temperature.csv and Water.csv files on that date in order to create a unified daily weather table. We combined the bus and L datasets into a single transit dataset with 2,461,407 observations. Then, we merged the transit table and the weather table on that date, resulting in a table called "transit_weather_merged" with 1,154,613 entries. Since the datasets cover different date ranges, this table only includes the dates where there was a successful date merge, i.e., the overlapping dates of the datasets.

### Open Data Licenses and Ethical Considerations

The NOAA data is open and under a CC0 license, which means it is completely open and no restrictions apply. NOAA does ask for attribution. NOAA also says that while you can change the data, you cannot call it "original NOAA data". Our tables are changed data; therefore we are not presenting them as NOAA data.

The CTA data is published by the City of Chicago on their public data portal. We are using this data as part of our class project, and we aren't selling or claiming it as official CTA data.

Neither of the sources contains personal data. All ridership data is counted per route or station per day, and no individual person can be identified. The ethical issue relates to how we interpret the data. Ridership can be affected by many other factors, such as holidays, service disruptions, and pandemics. Therefore, we avoid implying that changes in ridership are only due to weather conditions.

## Data Quality

We checked the quality of each dataset before and after any merging. The quality indicators checked included accuracy, completeness, timeliness, and consistency.

**Accuracy.** All four files come from official sources, the CTA through the Chicago Data Portal and NOAA's GHCN-Daily. We did not change any values from the source dataset except to fix format inconsistencies and the duplicate rows described under consistency. We checked for values that make no sense. The temperatures on Northerly Island range from -7 to 105°F, and TMIN is never higher than TMAX for any day. At Park Ridge, the highest daily precipitation amount is 4.74 inches, and the highest snowfall was 10.5 inches, both of which are feasible for Chicago. From a transit point of view, there were 15,677 L station rows with zero rides and 36 bus route rows with zero rides. These could be closures or real days with no riders, so we kept them and did not drop them.

**Completeness.** The bus file and L file have no missing values. The weather files have some missing values. Temperature.csv has 4,519 missing TMAX values. However, 4,496 of these come from Park Ridge station, because Park Ridge station does not measure temperature. On the other hand, Northerly Island station only has 23 missing TMAX, 50 missing TMIN, and 34 missing TOBS values. Northerly Island station has data for 7,563 out of the total of 7,810 days (about 97%). Water.csv has data for only 4,495 days out of a total of 5,527 days (about 81% of days). PRCP has 179 missing values, SNOW has 1,498 missing values, and SNWD has 3,391 missing values. We replaced the missing values with zero.

**Timeliness.** The bus and L data cover the time period starting from January 1, 2001 to August 31, 2026. The temperature data covers from June 1, 2005 till October 18, 2026, while precipitation data starts on August 31, 2011 and ends on October 17, 2026. However, due to the merge process keeping only the days with overlapping data, our analysis only covers the period when all variables were collected simultaneously.

**Consistency.** The two CTA files used MM/DD/YYYY dates, whereas the NOAA files used YYYY-MM-DD, so we standardized them all to one date format before combining them. Rides were recorded in text format with commas, so we converted them into numerical values. Station 40140 appears as "Skokie" and as "Dempster-Skokie," so we used the most recent version of the name. There were 618 rows of L station records in 2011 with the same station and date repeating twice with only minor count discrepancies; we resolved this issue by taking an average of them. The Temperature.csv file had two stations under one file, thereby producing two rows for each date in the first merge with the weather files, and we rectified this by handling the stations separately. In addition, the weather data comes from two stations that are approximately 17 miles apart, and thus, the temperature and precipitation values are not collected from the same physical location each day.

**After integration.** The transit table has 2,461,407 rows. The transit_weather_merged table has 1,154,613 rows. The merged table contains fewer rows because it only retains dates for which both ridership data and weather data are available.

## Data Cleaning (Gabe)

[max 1000 words] Summarize the data cleaning operations you
performed and explain how each operation addressed specific data quality issues in
your datasets.


## Findings (Brandon)

[~500 words] Description of any findings including numeric results and at least
one visualization (a visualization is required).


## Future work (Brandon)

[~500-1000 words] Brief discussion of any lessons learned and potential
future work.


## Challenges (Sree)

[~500 words] Discuss the main challenges you encountered while working
on the project.


## Reproducing (Steven/Gabe)

Sequence of steps required for someone else to reproduce your results.


## References

1.  Chicago Transit Authority. CTA - Ridership - Bus Routes - Daily Totals by Route. City of Chicago Data Portal. https://data.cityofchicago.org/Transportation/CTA-Ridership-Bus-Routes-Daily-Totals-by-Route/jyb9-n7fm
2.  Chicago Transit Authority. CTA - Ridership - 'L' Station Entries - Daily Totals. City of Chicago Data Portal. https://data.cityofchicago.org/Transportation/CTA-Ridership-L-Station-Entries-Daily-Totals/5neh-572f
3.  Menne, M.J., et al. (2012). Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. Stations USC00111550 and US1ILCK0192. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ
