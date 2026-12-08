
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

# Create histogram
plt.figure(figsize=(9, 5))

plt.hist(
    df["Sales"],
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Sales")
plt.xlabel("Sales Amount ($)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()
