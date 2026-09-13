import pandas as pd

file_path = "data/raw/GOS_2025_National_Report_Tables.xlsx"

sheet_name = "EMP_UG_ALL_2Y_AREA"

df = pd.read_excel(
    file_path,
    sheet_name=sheet_name,
    header=None
)

print(df.head(30).to_string())
print("\nShape:", df.shape)