import pandas as pd

file_path = "data/processed/abs_industry_2021_2026.csv"

df = pd.read_csv(
    file_path,
    parse_dates=["quarter"]
)

# South Australia only
sa = df[df["state"] == "South Australia"].copy()

# Remove total because we want individual industries
sa_industries = sa[
    sa["industry"] != "Total All Industries"
].copy()

print("SA rows:", sa_industries.shape[0])

print("\nIndustries:")
print(
    sa_industries["industry"]
    .drop_duplicates()
    .to_string(index=False)
)

print("\nLatest quarter:")
print(sa_industries["quarter"].max())

print("\nLatest industry data:")
latest = sa_industries[
    sa_industries["quarter"] == sa_industries["quarter"].max()
]

print(
    latest[
        ["industry", "main_jobs_000", "job_vacancies_000"]
    ]
    .sort_values("main_jobs_000", ascending=False)
    .to_string(index=False)
)

# Compare the first and latest observations
first_date = sa_industries["quarter"].min()
latest_date = sa_industries["quarter"].max()

first = sa_industries[
    sa_industries["quarter"] == first_date
][["industry", "main_jobs_000"]].copy()

latest = sa_industries[
    sa_industries["quarter"] == latest_date
][["industry", "main_jobs_000"]].copy()

comparison = first.merge(
    latest,
    on="industry",
    suffixes=("_2021", "_2026")
)

# Percentage change in main jobs
comparison["jobs_change_pct"] = (
    (comparison["main_jobs_000_2026"] - comparison["main_jobs_000_2021"])
    / comparison["main_jobs_000_2021"]
) * 100

comparison = comparison.sort_values(
    "jobs_change_pct",
    ascending=False
)

print("\nSA industry employment change:")
print(
    comparison[
        [
            "industry",
            "main_jobs_000_2021",
            "main_jobs_000_2026",
            "jobs_change_pct"
        ]
    ].to_string(index=False)
)