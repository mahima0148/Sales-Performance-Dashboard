
from pathlib import Path
import pandas as pd

# Project directory
project_root = Path(__file__).resolve().parents[2]

# File paths
input_path = project_root / "01_Dataset" / "Raw_Data" / "superstore_data.csv"
output_path = project_root / "01_Dataset" / "Cleaned_Data" / "superstore_cleaned.csv"

# Load original dataset
df = pd.read_csv(input_path)

print("Original dataset:", df.shape)

# 1. Remove duplicate rows
df = df.drop_duplicates()

# 2. Remove extra spaces from text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# 3. Convert date columns into datetime
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%m/%d/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%m/%d/%Y"
)

# 4. Convert Postal Code into string
df["Postal Code"] = (
    df["Postal Code"].astype(str).str.zfill(5)
)

# 5. Check missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 6. Save cleaned dataset
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Final shape:", df.shape)
print("Saved at:", output_path)
print("\nFinal data types:")
print(df.dtypes)
