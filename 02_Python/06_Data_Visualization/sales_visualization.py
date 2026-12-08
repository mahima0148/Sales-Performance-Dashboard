


from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load cleaned dataset
project_root = Path(__file__).resolve().parents[2]

file_path = (
    project_root
    / "01_Dataset"
    / "Cleaned_Data"
    / "superstore_cleaned.csv"
)

df = pd.read_csv(file_path, parse_dates=["Order Date"])

print("Dataset loaded successfully!")

# 2. Prepare data
category_sales = df.groupby("Category")["Sales"].sum()
region_profit = df.groupby("Region")["Profit"].sum()

df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()

# 3. Create dashboard
fig, axes = plt.subplots(
    2, 2,
    figsize=(20, 12),
    constrained_layout=True
)

# ---------------- BAR CHART ----------------
axes[0, 0].bar(
    category_sales.index,
    category_sales.values
)

axes[0, 0].set_title("Sales by Category", fontsize=14)
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Total Sales ($)")
axes[0, 0].tick_params(axis="x", labelrotation=10)

# ---------------- LINE CHART ----------------
axes[0, 1].plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

axes[0, 1].set_title("Monthly Sales Trend", fontsize=14)
axes[0, 1].set_xlabel("Month", labelpad=5)
axes[0, 1].set_ylabel("Total Sales ($)")

# Display every 6 months
axes[0, 1].set_xticks(
    range(0, len(monthly_sales), 6)
)

axes[0, 1].set_xticklabels(
    monthly_sales.index.astype(str)[::6],
    rotation=45,
    ha="right"
)

axes[0, 1].grid(True)

# ---------------- PIE CHART ----------------
axes[1, 0].pie(
    region_profit.values,
    labels=region_profit.index,
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title(
    "Profit Distribution by Region",
    fontsize=14
)

# ---------------- HISTOGRAM ----------------
axes[1, 1].hist(
    df["Sales"],
    bins=30,
    edgecolor="black"
)

axes[1, 1].set_title("Sales Distribution", fontsize=14)
axes[1, 1].set_xlabel("Sales Amount ($)")
axes[1, 1].set_ylabel("Frequency")

# 4. Main dashboard title
fig.suptitle(
    "Sales Performance Analysis Dashboard",
    fontsize=20
)

# 5. Save dashboard image
output_path = (
    project_root
    / "04_PowerBI"
    / "Dashboard_Screenshots"
    / "sales_visualization.png"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nDashboard saved successfully!")
print("Saved at:", output_path)

# 6. Display dashboard
plt.show()
