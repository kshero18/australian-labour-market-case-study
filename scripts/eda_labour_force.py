import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/labour_force_aus_sa_2021_2026.csv",
    parse_dates=["month"]
)

print(df.head())
print(df.groupby("geography")["unemployment_rate"].describe())

# Chart 

for geography in df["geography"].unique():

    subset = df[df["geography"] == geography]

    plt.plot(
        subset["month"],
        subset["unemployment_rate"],
        label=geography
    )

plt.title("Unemployment Rate: Australia vs South Australia")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.tight_layout()
plt.show()

# participation-rate chart

fig, ax = plt.subplots()

for geography in df["geography"].unique():

    subset = df[df["geography"] == geography]

    ax.plot(
        subset["month"],
        subset["participation_rate"],
        label=geography
    )

ax.set_title("Participation Rate: Australia vs South Australia")
ax.set_xlabel("Month")
ax.set_ylabel("Participation Rate (%)")
ax.legend()

plt.tight_layout()
plt.show()

# employment-to-population ratio chart

fig, ax = plt.subplots()

for geography in df["geography"].unique():

    subset = df[df["geography"] == geography]

    ax.plot(
        subset["month"],
        subset["employment_to_population_ratio"],
        label=geography
    )

ax.set_title("Employment to Population Ratio: Australia vs South Australia")
ax.set_xlabel("Month")
ax.set_ylabel("Employment to Population Ratio (%)")
ax.legend()

plt.tight_layout()
plt.show()