import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/processed/qilt_undergraduate_employment_by_study_area_2024_2025.csv"

df = pd.read_csv(file_path)

# Separate study areas from the national total
study_areas = df[df["study_area"] != "Total"].copy()

# Rank study areas by 2025 full-time employment
ranked = study_areas.sort_values(
    "full_time_employment_2025",
    ascending=True
)

print(
    ranked[
        ["study_area", "full_time_employment_2025"]
    ].to_string(index=False)
)

study_areas["fte_change"] = (
    study_areas["full_time_employment_2025"]
    - study_areas["full_time_employment_2024"]
)

change_ranked = study_areas.sort_values(
    "fte_change"
)

print("\nChange in full-time employment rate (2024 to 2025):")

print(
    change_ranked[
        [
            "study_area",
            "full_time_employment_2024",
            "full_time_employment_2025",
            "fte_change"
        ]
    ].to_string(index=False)
)

# chart

# horizontal change chart
plt.figure(figsize=(10, 8))

plt.barh(
    change_ranked["study_area"],
    change_ranked["fte_change"]
)

plt.axvline(0, linewidth=1)

plt.xlabel("Change in full-time employment rate (percentage points)")
plt.ylabel("Study area")
plt.title("Change in Undergraduate Full-Time Employment by Study Area, 2024–2025")

plt.tight_layout()
plt.show()

# National undergraduate benchmark
benchmark = df.loc[
    df["study_area"] == "Total",
    "full_time_employment_2025"
].iloc[0]

plt.figure(figsize=(10, 8))

plt.barh(
    ranked["study_area"],
    ranked["full_time_employment_2025"]
)

plt.axvline(
    benchmark,
    linestyle="--",
    label=f"Overall undergraduate rate ({benchmark:.1f}%)"
)

plt.xlabel("Full-time employment rate (%)")
plt.ylabel("Study area")
plt.title("Undergraduate Full-Time Employment by Study Area, 2025")

plt.legend()
plt.tight_layout()
plt.show()