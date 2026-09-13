import pandas as pd

file_path = "data/raw/State_pivot_table_June_quarter_2026.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Data 1",
    header=4,
    usecols="A:H"
)

# Keep variables relevant to our analysis
df = df[
    [
        "Quarter",
        "State/Territory",
        "Industry",
        "Main jobs ('000)",
        "Job vacancies ('000)"
    ]
].copy()

# Rename columns
df.columns = [
    "quarter",
    "state",
    "industry",
    "main_jobs_000",
    "job_vacancies_000"
]

# Convert types
df["quarter"] = pd.to_datetime(
    df["quarter"],
    errors="coerce"
)

df["main_jobs_000"] = pd.to_numeric(
    df["main_jobs_000"],
    errors="coerce"
)

df["job_vacancies_000"] = pd.to_numeric(
    df["job_vacancies_000"],
    errors="coerce"
)

# Keep our five-year study period
df = df[df["quarter"] >= "2021-01-01"].copy()

print(df.head())

print("\nShape:")
print(df.shape)

print("\nDate range:")
print(df["quarter"].min(), "to", df["quarter"].max())

print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicates:")
print(df.duplicated().sum())

# Save cleaned data to CSV for further analysis
output_path = "data/processed/abs_industry_2021_2026.csv"

df.to_csv(output_path, index=False)

print(f"\nSaved cleaned industry data to: {output_path}")