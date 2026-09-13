import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/processed/nero_selected_occupations_2021_2026.csv"

df = pd.read_csv(file_path, parse_dates=["date"])

# Focus on South Australia
sa = df[df["state_name"] == "SA"].copy()

# Adelaide SA4 regions only
adelaide_regions = [
    "Adelaide - Central and Hills",
    "Adelaide - North",
    "Adelaide - South",
    "Adelaide - West"
]

adelaide = sa[sa["sa4_name"].isin(adelaide_regions)].copy()

print("Adelaide rows:", adelaide.shape[0])
print("\nOccupations:")
print(adelaide["anzsco4_name"].drop_duplicates().to_string(index=False))

# chart 

latest_date = adelaide["date"].max()
one_year_ago = latest_date - pd.DateOffset(years=1)

latest = adelaide[adelaide["date"] == latest_date].copy()
previous = adelaide[adelaide["date"] == one_year_ago].copy()

comparison = latest.merge(
    previous[
        ["sa4_name", "anzsco4_code", "nsc_emp"]
    ],
    on=["sa4_name", "anzsco4_code"],
    suffixes=("_2026", "_2025")
)

comparison["pct_change_1yr"] = (
    (comparison["nsc_emp_2026"] - comparison["nsc_emp_2025"])
    / comparison["nsc_emp_2025"]
    * 100
)

print(
    comparison[
        ["sa4_name", "anzsco4_name", "pct_change_1yr"]
    ].sort_values("pct_change_1yr")
)

# summary 

occupation_summary = (
    comparison
    .groupby("anzsco4_name")
    .agg(
        regions_growing=("pct_change_1yr", lambda x: (x > 0).sum()),
        regions_declining=("pct_change_1yr", lambda x: (x < 0).sum()),
        median_change=("pct_change_1yr", "median")
    )
    .reset_index()
    .sort_values("median_change")
)

print("\nOccupation summary:")
print(occupation_summary.to_string(index=False))

registered_nurses = comparison[
    comparison["anzsco4_code"] == 2544
]

print("\nRegistered Nurses:")
print(
    registered_nurses[
        ["sa4_name", "pct_change_1yr"]
    ].to_string(index=False)
)

print(
    "\nMedian 1-year change:",
    registered_nurses["pct_change_1yr"].median()
)


# ICT occupations only for this visual
ict_codes = [2611, 2612, 2613, 2621, 2631, 2632]

ict_comparison = comparison[
    comparison["anzsco4_code"].isin(ict_codes)
].copy()

ict_summary = (
    ict_comparison
    .groupby("anzsco4_name")
    .agg(
        regions_growing=("pct_change_1yr", lambda x: (x > 0).sum()),
        regions_declining=("pct_change_1yr", lambda x: (x < 0).sum()),
        median_change=("pct_change_1yr", "median")
    )
    .reset_index()
)

plot_data = ict_summary.sort_values("median_change")

# chart

# Sort occupations by median one-year change
#plot_data = occupation_summary.sort_values("median_change")

plt.figure(figsize=(10, 6))

plt.barh(
    plot_data["anzsco4_name"],
    plot_data["median_change"]
)

# Zero line separates growth from decline
plt.axvline(0, linewidth=1)

plt.xlabel("Median 1-year employment change across Adelaide SA4 regions (%)")
plt.ylabel("ICT occupation")
plt.title(
    "Recent Employment Change in ICT Occupations\n"
    "across Adelaide SA4 Regions"
)

plt.tight_layout()

plt.savefig(
    "outputs/nero_ict_adelaide_1yr_change.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()