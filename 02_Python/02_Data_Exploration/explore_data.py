
from pathlib import Path
import pandas as pd

# Load dataset
project_root = Path(__file__).resolve().parents[2]
file_path = project_root / "01_Dataset" / "Raw_Data" / "superstore_data.csv"

df = pd.read_csv(file_path)

# 1. Dataset overview
print("\n===== DATASET OVERVIEW =====")
print("Shape:", df.shape)
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. First and last records
print("\n===== FIRST 5 RECORDS =====")
print(df.head())

print("\n===== LAST 5 RECORDS =====")
print(df.tail())

# 3. Column information
print("\n===== DATASET INFORMATION =====")
df.info()

# 4. Statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# 5. Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 6. Duplicate records
print("\n===== DUPLICATE RECORDS =====")
print("Total duplicates:", df.duplicated().sum())

# 7. Data types
print("\n===== DATA TYPES =====")
print(df.dtypes)

# 8. Unique values
print("\n===== UNIQUE VALUES =====")
print(df.nunique())

print("\n===== EXPLORATION COMPLETED =====")
