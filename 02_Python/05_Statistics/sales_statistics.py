
from pathlib import Path
import pandas as pd

# 1. Load cleaned dataset
project_root = Path(__file__).resolve().parents[2]

file_path = (
    project_root
    / "01_Dataset"
    / "Cleaned_Data"
    / "superstore_cleaned.csv"
)

df = pd.read_csv(file_path)

print("===== SALES STATISTICS ANALYSIS =====")
print("Dataset loaded successfully!")
print("Total Records:", len(df))

# 2. Select numerical columns
columns = ["Sales", "Profit", "Quantity", "Discount"]

# 3. MEAN
print("\n===== MEAN (AVERAGE) =====")
for column in columns:
    print(column, ":", round(df[column].mean(), 2))

# 4. MEDIAN
print("\n===== MEDIAN (MIDDLE VALUE) =====")
for column in columns:
    print(column, ":", round(df[column].median(), 2))

# 5. MODE
print("\n===== MODE (MOST FREQUENT VALUE) =====")
for column in columns:
    print(column, ":", df[column].mode().iloc[0])

# 6. VARIANCE
print("\n===== VARIANCE =====")
for column in columns:
    print(column, ":", round(df[column].var(), 2))

# 7. STANDARD DEVIATION
print("\n===== STANDARD DEVIATION =====")
for column in columns:
    print(column, ":", round(df[column].std(), 2))

# 8. CORRELATION
print("\n===== CORRELATION MATRIX =====")
correlation = df[columns].corr()
print(correlation.round(2))

# 9. Sales and Profit relationship
sales_profit_corr = df["Sales"].corr(df["Profit"])

print("\n===== SALES VS PROFIT =====")
print("Correlation:", round(sales_profit_corr, 2))

print("\n===== STATISTICS ANALYSIS COMPLETED =====")
