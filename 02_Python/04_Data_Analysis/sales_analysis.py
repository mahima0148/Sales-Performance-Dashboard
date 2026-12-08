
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

df = pd.read_csv(file_path, parse_dates=["Order Date", "Ship Date"])

print("===== SALES PERFORMANCE ANALYSIS =====")

# 2. Calculate KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100

print("\n--- KEY PERFORMANCE INDICATORS ---")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Profit Margin: {profit_margin:.2f}%")

# 3. Sales by Category
print("\n--- SALES BY CATEGORY ---")
category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)
print(category_sales)

# 4. Profit by Region
print("\n--- PROFIT BY REGION ---")
region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)
print(region_profit)

# 5. Top 10 Products
print("\n--- TOP 10 PRODUCTS BY SALES ---")
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_products)

# 6. Monthly Sales Trend
print("\n--- MONTHLY SALES TREND ---")
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

print("\n===== ANALYSIS COMPLETED =====")
# 7. Best and Worst Sales Month

best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()

print("\n--- BEST AND WORST SALES MONTH ---")
print("Best Month:", best_month)
print("Highest Sales:", monthly_sales.max())

print("Worst Month:", worst_month)
print("Lowest Sales:", monthly_sales.min())