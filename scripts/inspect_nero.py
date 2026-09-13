import pandas as pd

file_path = "data/raw/2026-08_shiny_df.csv"

df = pd.read_csv(file_path)

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 10 rows:")
print(df.head(10).to_string(index=False))

print("\nData types:")
print(df.dtypes)

# What has happened to employment in ICT-related occupations?

ict_occupations = (
    df[
        df["anzsco4_name"].str.contains(
            "Software|ICT|Data|Database|Computer|Network|Web",
            case=False,
            na=False
        )
    ][["anzsco4_code", "anzsco4_name"]]
    .drop_duplicates()
    .sort_values("anzsco4_name")
)

print("\nPotential ICT-related occupations:")
print(ict_occupations.to_string(index=False))

# latest employment movement

# Convert date to datetime
df["date"] = pd.to_datetime(df["date"])

core_ict_codes = [2611, 2612, 2613, 2621, 2631, 2632]

ict = df[df["anzsco4_code"].isin(core_ict_codes)].copy()

print("\nICT date range:")
print(ict["date"].min(), "to", ict["date"].max())

print("\nSA4 regions represented:")
print(ict["sa4_name"].nunique())

print("\nStates:")
print(ict["state_name"].value_counts())

# Do strong graduate outcomes in healthcare coincide with employment growth in relevant healthcare occupations?

health_occupations = (
    df[
        df["anzsco4_name"].str.contains(
            "Nurs|Medical|Health|Pharmac|Physio|Therap|Dent|Psych|Radiolog|Paramedic",
            case=False,
            na=False
        )
    ][["anzsco4_code", "anzsco4_name"]]
    .drop_duplicates()
    .sort_values("anzsco4_name")
)

print("\nPotential healthcare-related occupations:")
print(health_occupations.to_string(index=False))