import pandas as pd

file_path = "data/raw/State_pivot_table_June_quarter_2026.xlsx"

xls = pd.ExcelFile(file_path)

print("Sheet names:")
print(xls.sheet_names)

# Inspect underlying data sheet without assuming headers
df = pd.read_excel(
    file_path,
    sheet_name="Data 1",
    header=None
)

print("\nShape:")
print(df.shape)

print("\nFirst 20 rows:")
print(df.head(20).to_string(index=False, header=False))

# inspect categories

# Load using the actual header row
data = pd.read_excel(
    file_path,
    sheet_name="Data 1",
    header=4,
    usecols="A:H"
)

print("\nColumns:")
print(data.columns.tolist())

print("\nStates/Territories:")
print(data["State/Territory"].drop_duplicates().to_string(index=False))

print("\nIndustries:")
print(data["Industry"].drop_duplicates().to_string(index=False))

print("\nDate range:")
print(data["Quarter"].min(), "to", data["Quarter"].max())

print("\nShape after loading actual data:")
print(data.shape)