import pandas as pd

file_path = "data/raw/2026-08_shiny_df.csv"

df = pd.read_csv(file_path)

# Convert date
df["date"] = pd.to_datetime(df["date"])

# ICT occupations selected for analysis
selected_occupation_codes = [
    # ICT
    2611,
    2612,
    2613,
    2621,
    2631,
    2632,

    # Healthcare
    2544,  # Registered Nurses
    2525   # Physiotherapists
]

ict = df[
    df["anzsco4_code"].isin(selected_occupation_codes)
    & (df["date"] >= "2021-08-01")
].copy()

# Remove exported index column
ict = ict.drop(columns=["Unnamed: 0"])

print(ict.head())
print("\nShape:", ict.shape)
print("\nDate range:", ict["date"].min(), "to", ict["date"].max())
print("\nMissing values:")
print(ict.isna().sum())

print("\nDuplicate rows:")
print(ict.duplicated().sum())

# Which ICT occupations have grown or declined in South Australian regions over the last 1 year and 5 years?

# South Australia only
sa_ict = ict[ict["state_name"] == "SA"].copy()

latest_date = sa_ict["date"].max()
one_year_ago = latest_date - pd.DateOffset(years=1)
five_years_ago = latest_date - pd.DateOffset(years=5)

latest = sa_ict[sa_ict["date"] == latest_date][
    ["sa4_name", "anzsco4_code", "anzsco4_name", "nsc_emp"]
].rename(columns={"nsc_emp": "employment_2026"})

one_year = sa_ict[sa_ict["date"] == one_year_ago][
    ["sa4_name", "anzsco4_code", "nsc_emp"]
].rename(columns={"nsc_emp": "employment_2025"})

five_year = sa_ict[sa_ict["date"] == five_years_ago][
    ["sa4_name", "anzsco4_code", "nsc_emp"]
].rename(columns={"nsc_emp": "employment_2021"})

comparison = (
    latest
    .merge(one_year, on=["sa4_name", "anzsco4_code"], how="left")
    .merge(five_year, on=["sa4_name", "anzsco4_code"], how="left")
)

comparison["change_1yr"] = (
    comparison["employment_2026"]
    - comparison["employment_2025"]
)

comparison["change_5yr"] = (
    comparison["employment_2026"]
    - comparison["employment_2021"]
)

comparison["pct_change_1yr"] = (
    comparison["change_1yr"]
    / comparison["employment_2025"]
    * 100
)

comparison["pct_change_5yr"] = (
    comparison["change_5yr"]
    / comparison["employment_2021"]
    * 100
)

print("\nSA ICT employment change:")
print(
    comparison.sort_values(
        ["sa4_name", "anzsco4_name"]
    ).to_string(index=False)
)

# cleaned data saved to CSV for further analysis

output_path = "data/processed/nero_selected_occupations_2021_2026.csv"

ict.to_csv(output_path, index=False)

print(f"\nSaved cleaned NERO data to: {output_path}")