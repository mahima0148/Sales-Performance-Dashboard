
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
project_root = Path(__file__).resolve().parents[2]

file_path = (
    project_root
    / "01_Dataset"
    / "Cleaned_Data"
    / "superstore_cleaned.csv"
)

df = pd.read_csv(file_path)

# Calculate profit by region
region_profit = df.groupby("Region")["Profit"].sum()

# Create pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    region_profit.values,
    labels=region_profit.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Profit Distribution by Region")
plt.tight_layout()
plt.show()
