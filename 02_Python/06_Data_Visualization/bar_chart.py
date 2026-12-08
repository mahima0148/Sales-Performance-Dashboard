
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

# Calculate category-wise sales
category_sales = df.groupby("Category")["Sales"].sum()

# Create bar chart
plt.figure(figsize=(9, 5))
plt.bar(category_sales.index, category_sales.values)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales ($)")

plt.tight_layout()
plt.show()
