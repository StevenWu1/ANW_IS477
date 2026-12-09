import pandas as pd
import matplotlib.pyplot as plt
from dataset_creation import dataset
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent   # .../ANW_IS477
VIS  = ROOT / "Visualizations"
VIS.mkdir(parents=True, exist_ok=True)

df = dataset()
df.head()

snow_rain = (
    df
    .set_index("date")
    .resample("MS")[['PRCP','SNOW']]
    .sum()
    .reset_index()
)

monthly = (
    df
    .set_index("date")
    .groupby("mode")["rides"]
    .resample("MS")
    .sum()
    .unstack("mode")
    .reindex(snow_rain['date'])
)

fig, ax = plt.subplots(figsize=(12, 5))
snow_rain.plot(x = "date", kind = "bar", stacked = True, width = 1, ax = ax, color = ['#264653', '#2A9D8F'])

ax2 = ax.twinx()
x = range(len(snow_rain))
colors = ['#F4A261', '#E76F51']
smooth = monthly.rolling(3, center=True, min_periods=1).mean()
for i, col in enumerate(smooth.columns):
    ax2.plot(x, smooth[col].values, label=col, linewidth=1.5, color = colors[i])
ax2.set_ylabel("Total Rides")

ticks = ax.get_xticks()
labels = snow_rain["date"].dt.strftime("%b %Y")
ax.set_xticks(ticks[::6])
ax.set_xticklabels(labels[::6], rotation=45, ha="right")

ax.set_title("Monthly Precipitation + Snow")
ax.set_xlabel("Date")
ax.set_ylabel("Precipitation / Snow (in)")
# ax.legend(title="Type")
ax.grid(alpha=0.3)

h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, title="Type")

ax.grid(False)
plt.tight_layout()
plt.savefig(VIS / "MonthlyRainSnowRider.png")

temp = (
    df
    .set_index("date")
    .resample("MS")[['TMEAN']]
    .mean()
    .reset_index()
)

monthly = (
    df
    .set_index("date")
    .groupby("mode")["rides"]
    .resample("MS")
    .sum()
    .unstack("mode")
    .reindex(snow_rain['date'])
)

fig, ax = plt.subplots(figsize=(12, 5))
temp.plot(x = "date", kind = "bar", width = 1, ax = ax, color = ['#264653'])


ax2 = ax.twinx()
x = range(len(snow_rain))
colors = ['#F4A261', '#E76F51']
smooth = monthly.rolling(3, center=True, min_periods=1).mean()
for i, col in enumerate(smooth.columns):
    ax2.plot(x, smooth[col].values, label=col, linewidth=2.5, color = colors[i])
ax2.set_ylabel("Total Rides")

ticks = ax.get_xticks()
labels = snow_rain["date"].dt.strftime("%b %Y")
ax.set_xticks(ticks[::6])
ax.set_xticklabels(labels[::6], rotation=45, ha="right")

ax.set_title("Monthly Temperature + Ridership")
ax.set_xlabel("Date")
ax.set_ylabel("Temperature")
# ax.legend(title="Type")
ax.grid(alpha=0.3)

h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, title="Type")

ax.grid(False)
plt.tight_layout()
plt.savefig(VIS / "MonthlyTempRider.png")
plt.show()