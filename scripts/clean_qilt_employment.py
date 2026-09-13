import pandas as pd

file_path = "data/raw/GOS_2025_National_Report_Tables.xlsx"
sheet_name = "EMP_UG_ALL_2Y_AREA"

raw = pd.read_excel(
    file_path,
    sheet_name=sheet_name,
    header=None
)

# Extract only the actual data rows
df = raw.iloc[4:26, 1:10].copy()

print(df.head())
print("\nShape:", df.shape)

# Readable

df.columns = [
    "study_area",
    "full_time_employment_2024",
    "full_time_employment_2025",
    "overall_employment_2024",
    "overall_employment_2025",
    "labour_force_participation_2024",
    "labour_force_participation_2025",
    "age_30_or_under_2024",
    "age_30_or_under_2025"
]

print(df.head())
print("\nColumns:")
print(df.columns.tolist())

# Indexing

df = df.reset_index(drop=True)

numeric_columns = df.columns[1:]

df[numeric_columns] = df[numeric_columns].apply(
    pd.to_numeric,
    errors="coerce"
)

print(df.head())
print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isna().sum())

# Saving cleaned data

output_path = "data/processed/qilt_undergraduate_employment_by_study_area_2024_2025.csv"

df.to_csv(output_path, index=False)

print("\nSaved cleaned dataset to:")
print(output_path)