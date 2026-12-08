

from pathlib import Path
import pandas as pd

# Get project root directory
project_root = Path(__file__).resolve().parents[2]

# Correct dataset path
file_path = project_root / "01_Dataset" / "Raw_Data" / "superstore_data.csv"

# Load dataset
df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())
