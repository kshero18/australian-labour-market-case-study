import pandas as pd


def extract_labour_force(file_path, geography):
    # Read raw ABS worksheet
    df = pd.read_excel(
        file_path,
        sheet_name="Data1",
        header=None
    )

    # Metadata
    descriptions = df.iloc[0]
    series_types = df.iloc[2]

    # Measures we want
    measures = {
        "employment_total": "Employed total",
        "employment_to_population_ratio": "Employment to population ratio",
        "unemployed_total": "Unemployed total",
        "unemployment_rate": "Unemployment rate",
        "participation_rate": "Participation rate"
    }

    selected_columns = [0]
    new_names = ["month"]

    # Find the correct column based on metadata
    for new_name, search_term in measures.items():

        matches = []

        for col in df.columns[1:]:

            description = str(descriptions[col])
            series_type = str(series_types[col])

            if (
                description.startswith(search_term + " ;")
                and "Persons" in description
                and series_type == "Seasonally Adjusted"
            ):
                matches.append(col)

        if len(matches) != 1:
            raise ValueError(
                f"Expected one match for {search_term}, "
                f"but found {len(matches)}"
            )

        selected_columns.append(matches[0])
        new_names.append(new_name)

    # Extract observations
    clean_df = df.iloc[10:, selected_columns].copy()
    clean_df.columns = new_names

    # Convert date
    clean_df["month"] = pd.to_datetime(
        clean_df["month"],
        errors="coerce"
    )

    # Convert measures to numeric
    for column in new_names[1:]:
        clean_df[column] = pd.to_numeric(
            clean_df[column],
            errors="coerce"
        )

    # Keep study period
    clean_df = clean_df[
        clean_df["month"] >= "2021-01-01"
    ].copy()

    # Geography
    clean_df["geography"] = geography

    return clean_df


# Australia
australia = extract_labour_force(
    "data/raw/62020001.xlsx",
    "Australia"
)

# South Australia
south_australia = extract_labour_force(
    "data/raw/62020005.xlsx",
    "South Australia"
)

print("AUSTRALIA")
print(australia.tail())

print("\nSOUTH AUSTRALIA")
print(south_australia.tail())

#Combine the datasets

# Combine Australia and South Australia
labour_force = pd.concat(
    [australia, south_australia],
    ignore_index=True
)

# Basic quality checks
print("\nCOMBINED DATASET")
print(labour_force.head())
print(labour_force.tail())

print("\nSHAPE")
print(labour_force.shape)

print("\nMISSING VALUES")
print(labour_force.isna().sum())

print("\nDUPLICATES")
print(labour_force.duplicated().sum())

print("\nDATA TYPES")
print(labour_force.dtypes)

# Save processed dataset
output_path = "data/processed/labour_force_aus_sa_2021_2026.csv"

labour_force.to_csv(
    output_path,
    index=False
)

print(f"\nSaved to: {output_path}")