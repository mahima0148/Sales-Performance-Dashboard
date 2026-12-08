# PYTHON DATA ANALYSIS DOCUMENTATION

1. Introduction
Python was used to explore, clean, analyze and visualize the Sample Superstore dataset.

2. Libraries Used
 Pandas: Data manipulation and analysis.
 NumPy: Numerical operations.
 Matplotlib: Data visualization.

3. Data Collection
The dataset was loaded using Pandas.

```python
import pandas as pd

df = pd.read_csv("superstore_data.csv")

print(df.head())
print(df.shape)
```

 4. Data Exploration
The following operations were performed:

head()
tail()
info()
describe()
isnull().sum()
duplicated().sum()

 5. Data Cleaning
Data cleaning included:
 Checking missing values.
 Checking duplicate records.
 Converting date columns into datetime format.
 Preparing the cleaned dataset.

Output file: superstore_cleaned.csv

Final dataset shape: 9,994 rows × 21 columns.

6. Data Analysis

# Key Performance Indicators
 Total Sales: $2,297,200.86
 Total Profit: $286,397.02
 Total Orders: 5,009
 Total Customers: 793
 Total Quantity: 37,873
 Profit Margin: 12.47%

# Sales by Category
 Technology: $836,154.03
 Furniture: $741,999.80
 Office Supplies: $719,047.03

# Profit by Region
 West: $108,418.45
 East: $91,522.78
 South: $46,749.43
 Central: $39,706.36

# 7. Statistical Analysis

Mean:
 Sales: 229.86
 Profit: 28.66
 Quantity: 3.79
 Discount: 0.16

Median:
 Sales: 54.49
 Profit: 8.67
 Quantity: 3
 Discount: 0.20

# 8. Data Visualization
The following charts were created:
 Bar Chart
 Pie Chart
 Line Chart
 Histogram

These charts help understand category performance, sales distribution and monthly trends.

# 9. Conclusion
Python helped transform raw sales data into meaningful information through data cleaning, statistical analysis and visualization.