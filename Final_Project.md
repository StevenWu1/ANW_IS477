# Analyzing the Patterns between Weather and Public Transportation Ridership

Contributors: 

- Steven Wu
  - Initial Dataset Cleaning and Exploration
  - Reproducibility and Documentation
  - Creation of Final Visualizations and Analysis
  - Improved Streamlining of Code
- Gabe Ruiz Camargo
  - Data cleaning and dataset merging
  - Data Handling documentation
  - Creation of Final visualization and Analysis
- Sree Datla
  - Data Profile and Data Quality Assessment
  - Data Dictionary and Metadata File
  - Dataset Licensing and References
  - Summary and Challenges Sections
- Brandon Gacek
  - Made portion of visulizations
  - Conducting numeric analysis
  - Derived valid applications and conclusions from analysis
  - Explained potential changes for future work on datasets

## Summary

Our project is examining how the weather impacts public transportation usage in Chicago. Weather is often a key factor in the ways by which people get around a city. A very cold or snowy day could be a factor that causes some individuals to use the bus instead of walking. It may also mean others decide to stay at home and not go out at all. If such behavior patterns are indeed real and able to be measured, they may be useful for the Chicago Transit Authority (CTA) as they plan service offerings, such as when to add or reduce service through the addition or subtraction of buses or trains.

Our research questions were:
- What effect do specific weather conditions have on public transportation ridership in Chicago?
- Do we see ridership increase or decrease under certain conditions? Which ones?
- Why do we think a relationship (or lack of one) exists, and can we draw conclusions that could be useful for the CTA's planning?

To answer these questions, we employed four datasets obtained from two data sources. From the Chicago Data Portal, we selected the daily CTA bus ridership statistics based on route and the number of people entering each L station on a daily basis. With NOAA's GHCN-Daily data source, we obtained daily temperature records from the Chicago Northerly Island station and daily precipitation and snow records from the Park Ridge station. The ridership data spans from January 1, 2001, to August 31, 2026, while the temperature records start in 2005 and the precipitation and snow records begin in 2011.

We first processed the datasets individually. Specifically, we converted ride counts from text with commas into numerical form; we standardized the date format and removed duplicates and inconsistencies (i.e. averaged 618 duplicate rows from 2011 of the "L" data), and filled in any gaps in precipitation and snow accumulation. After we had processed the L and bus datasets independently, we merged both into one large transit table and joined them to the weather table on date of occurrence. Ultimately, the combined weather and transit dataset contains just over a million rows, keeping only the rows where both weather and transit data were present.

From our research and graphs, the major theme in ridership data has not been related to the weather, but time. Bus usage was already decreasing prior to the pandemic, when it went from ~313 million rides in 2012 to ~236 million rides in 2019. Usage was ~120 million rides in 2020, then slowly recovered through to 2025, where it reached ~199 million. The type of day has a tremendous effect on ridership, where the average route has 6,128 daily riders during the workweek, while a route is going to only see 5,419 riders on a Saturday, and 4,142 riders on a Sunday or a holiday.

When we examined the number of daily riders using public transport buses with temperature, we could observe no clear trend or correlation because the effect of temperature is relatively small when compared to other factors that change daily. There was, however, one pattern that was more apparent. On particularly cold days, below 20 degrees Fahrenheit, ridership decreased, although there are not many of those days in the data, meaning we were careful not to draw strong conclusions regarding it.

Overall, our results suggest that temperature is only weakly connected to ridership and only at the extremes. Other aspects, like long-term trends, the pandemic and the day of the week, matter much more for the ridership data.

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

## Data Cleaning

Our cleaning process started before manipulating the databases with code. In the website where we got our weather data, there’s a ton of information you can collect about each of the stations, from humidity to particles in the air, you can go really in-depth into what type of details you get about the air. We decided to lock in on temperature and rain to make the potential process of creating heatmaps and merging much easier. 

Once we had the databases loaded, we then needed to remove unnecessary data and merge the temperature and weather into a single weather dataset to further manipulate. In both the temperature and rain datasets, we removed any column that had “Attribute” in the title, as we only care about numerical data for the purposes of this project. Next was the left merge from weather to rain using the common ID of the date. Lastly, we split the data into the daily values to better analyze and graph them later.

A similar process was done with the bus and train data. We made a function that takes a table and adds a column stating whether it's a bus or train and that standardizes datetime so it merges nicely with the weather data. The biggest issue here came from whether we wanted to merge all the data together or if we wanted to differentiate the weather station we collected the data from for each entry. At the time of cleaning, we hadn’t made up our minds, so we did both. We later found that one of the stations had a ton of holes and missing data, so merging was just a time consumer in the end. Next up was to merge the weather and transit data into a usable dataset for the visualization and analysis members to use.

The last bit of cleaning we did involved fixing the missing values in the merged data as well as chopping off unnecessary data. Through our analysis we found that the Park Ridge weather station had a ton of missing values and was mostly unusable, so instead of merging or keeping separate, we only worked with the Chicago dataset for precipitation but kept both for the climate one, as that one was significantly more complete. As for the missing values, the technique we used to fill them in was to average out the values 2 days ahead and behind to create a middle point of the trends. While it is possible to map them out with time series modeling and predicting programs, that was outside the scope of this particular project. After filtering the data, it was time to start making some visualizations. 


## Findings

The findings of our explanation regard the relationships between specific variables in an attempt to answer the broader question about weather's impact on public transportation ridership in Chicago.

In our initial visualizations used to explore each dataset, we found average daily bus ridership in the city to have the most people on weekdays (bus-700,000, L-460,000), followed by Saturdays (bus-440,000, L-295,000), then Sundays (bus-315,000, L-215,000). Total, the bus route 79 was by far the most popular, having around 230 million rides total in our dataset's time range, with route 9 coming in second at around 190 million total rides. From 2001 (when our dataset begins) to 2013, total bus ridership hovered around 26 million before slowly beginning to decline to around 18 million in 2019. Due to Coronavirus, there was then a sharp dip in ridership to only around 600,000 before climbing up to 1.7 million where it sits as of 2026.

We created a chart to visualize the pattern of snow and rainfall amounts over the years that can be seen below.

<img width="1200" height="500" alt="image" src="https://github.com/user-attachments/assets/25a20532-5be6-435e-af60-5d02d02a2e01" />

2025 experienced a massive amount of snow in the beginning of the year, whereas years 2016-2018 and 2022-2025 did not experience nearly as much, the latter range representing amounts below what is typical.

We saw only a slight increase in average daily ridership for buses when it was rainy as compared to when it was dry (601,769 vs. 609,947). The change was approximately the same in the L train lines (400,899 vs. 410,747). These changes of only ~10,000 people point to a very small impact on ridership, if any, of rain conditions.

With all of the observations included in our joined dataset, attempting to compare daily L and bus ridership to temperature left us with mostly inconclusive results. Below are visualizations comparing L ridership to average temperature and bus ridership to maximum temperature.

<img width="1200" height="500" alt="image" src="https://github.com/user-attachments/assets/f1e00dec-0e75-4cb9-8fe6-3d4809b60fc9" />

This visualization does show a clearer pattern, but it's not completely proven to be correlated. As you can see, the time periods in which it is much hotter see a lot less passengers in public transport. This could be to people wanting to stay indoors when it's unbearably hot or because they're traveling away from the city during the summer so there's just less people overall in the city. 

Our visual and numeric analysis reflects only a few patterns that could reasonably be applied for future planning. For example, precipitation seems to have little impact on the amount of riders on both buses and train, albeit slight increases in demand should be expected.

## Future Work

While our analysis generated some interesting visualizations, the conclusions that could be drawn were limited. For future work, it might be beneficial to add more datasets that expand on potential causes of ridership amounts if any. If our goal is to find what causes ridership to increase or decrease, we also should attempt to understand first the ridership variable in context (outside of the dataset and simply thinking logically). Would ridership decrease under typical changing conditions? Is there a regular reason people wouldn't need to use public transportation? The answer to these questions is likely not, since people living far need to travel to work or necessary front-line places like grocery stores. This was the inherent flaw in our analysis. Analyzing ridership this way helps us pinpoint what may impact the variable. If brainstorming produces valid ideas that could be potentially be useful in city planning (maybe unlike weather), then appending the dataset to the current one and reanalyzing could be useful.

Aside from that, potentially the best advice moving forward to keep the goal of enhancing city planning around public transportation is to determine how demand for public transportation is spread throughout the city, for example by introducing station locations for buses and trains and corresponding ridership amounts and times. To remain with the weather planning, we may need to look for other ways cities can plan around it besides ridership -- something that would be more variably impacted by it.

## Challenges

The first problem we came across was the weather data itself. We downloaded Temperature.csv from the Northerly Island station and it was not all from the Northerly Island station, it had rows from two different stations in it. Park Ridge doesn't measure temperature, so all 4,496 of its rows were blank for every temperature measurement. When merging these weather data sets, we ended up with two rows for most dates instead of one, since we were merging the Northerly Island station and the Park Ridge station data sets.

We also had a similar issue when our temperature and precipitation data were from two separate weather stations about 17 miles apart. This resulted in temperature and rain measures for the same day being taken at separate points. Additionally, precipitation data begins from the year 2011 only, whereas ridership data dates back to 2001. This led to an instance where the data for ridership in the earlier periods could not be associated with any rain or snow data and got excluded from the merge process.

One of our difficulties was dealing with missing data. We had about 75% of snow depth data and about 33% of snowfall data missing from Park Ridge. In order to overcome this issue, we set all of the missing data points to zero; however, this may not have been accurate, since a missing value does not always mean the site had no snow during that period of time. Another difficulty was dealing with L station rows and bus route rows with zero trips. We had 15,677 L station rows and 36 bus route rows with no passengers, and since there was no indicator for these, we could not know if the stations were simply closed or if there were days with zero riders.

The large size of the data further complicated things. With over a million rows of data once we merged everything and a significant number of days, it was hard to see anything in a simple visual like the graph showing temperature against daily rides. It turned into something resembling a large cloud of points, making it hard to determine any sort of trend.

There were also problems when trying to work as a group using notebooks separately. We all had our notebooks and we even had one problem, when someone read the data from a Google Colab path instead of from the "Data" folder in the repository. Then we needed to fix the paths so the code could work if someone would try to download the project and run it.

My personal challenge was to update documentation according to the code or data as they changed. There were many such numbers like the total number of rows, missing values, and time ranges for the data to check against actual datasets. Sometimes, they didn't match what we had said in our plan. For example, we mentioned that ridership data was available until 31 July, 2026, while the files themselves went up to 31 August, 2026. It was also difficult to find the licensing information for some of our data providers. NOAA clearly shared data under the CC0 license, but I had to go under the City's terms when referencing CTA data, because no specific license is listed for the CTA ridership datasets.


## Reproducing
This section will cover everything that is needed to set up the environment, obtain the datasets, and verify the outputs.

System Requirements
•	macOS, Linux, or Windows
•	Python 3.8 or higher (tested on Python 3.12)
•	Approximately 250 MB of free disk space
•	internet access for initial data for cloning the repository, installing Python packages, and downloading the raw data

### Step 1: Clone the Repository
```bash
git clone https://github.com/StevenWu1/ANW_IS477.git
```
### Step 2: Set Up the Python Environment using Pip and Venv

```bash
python -m venv venv
source venv/bin/activate
pip install pandas
pip install numpy
pip install matplotlib
```

Step 3: Obtain and Verify the Data
The raw CTA ridership files and the weather data are both small enough to be uploaded to GitHub and are thus included in the Data/ folder. You may also download the data yourself from the links in the reference section.

```text
ANW_IS477/
├── Code/
│   ├── dataset_creation.py
│   ├── deep_clean.ipynb
│   └── ... (final analysis scripts/notebooks)
├── Data/
│   ├── Bus_Routes.csv
│   ├── L_Stations.csv
│   ├── Temperature.csv
│   └── Water.csv
├── Visualizations/
│   └── MonthlyRainSnowRider.png
│   └── MonthlyTempRider.png
├── DataDict.md
├── metadata.json
└── Final_Project.md
```

Before running the pipeline, verify the SHA-256 checksums of the raw files against metadata.json:

### Replace * with name of file
```bash
shasum -a 256 Data/*.csv
```

Expected SHA-256 checksums:
* `Bus_Routes.csv`: `af9267378d37ff28bcd31e23574606a06415daa4518384b34b2d82003bde53f5`
* `L_Station.csv`: `83dad75cb7ac3fa7aa35b294cd77a10067513b47fed64398f4fcb1d156855508`
* `Temperature.csv`: `3f2cc9e1d8cd46429beafa7540acc91e84daa88c10cfafebbca21afdb4dc69d9`
* `Water.csv`: `2e63fcaff3f020bf90c58fb87f07d4e7329df1fe82a4df0b00cf6195a40089e0`

### Workflow
This section documents the executive steps of the pipeline. 

#### Option A: Run everything at once:
```bash python run_all.py```

This single command will execute the data cleaning, weather-transit merging, summary statistics, and figure generation in sequence.

#### Option B: Run step-by-step
1.	Open `Final_Visualizations.ipynb` in Jupyter or VS Code
2.	Click Run All to execute each step in order: from loading and cleaning the raw CSVs via `dataset_creation.py` and generating summary statistics and figures in the `Visualizations` folder.




## References

1.  Chicago Transit Authority. CTA - Ridership - Bus Routes - Daily Totals by Route. City of Chicago Data Portal. https://data.cityofchicago.org/Transportation/CTA-Ridership-Bus-Routes-Daily-Totals-by-Route/jyb9-n7fm
2.  Chicago Transit Authority. CTA - Ridership - 'L' Station Entries - Daily Totals. City of Chicago Data Portal. https://data.cityofchicago.org/Transportation/CTA-Ridership-L-Station-Entries-Daily-Totals/5neh-572f
3.  Menne, M.J., et al. (2012). Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. Stations USC00111550 and US1ILCK0192. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ
