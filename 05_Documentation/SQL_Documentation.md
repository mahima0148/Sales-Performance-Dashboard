# ORACLE SQL DOCUMENTATION

# 1. Introduction
Oracle SQL was used to practice database creation, data retrieval, filtering, aggregation and relational operations.

# 2. Database Tables
Two practice tables were used:

# CUSTOMERS
Contains customer information.

# SALES
Contains order and sales information.

The practice SALES table contained:
- ORDER_ID
- CUSTOMER_NAME
- CATEGORY
- SALES_AMOUNT

# 3. SQL Concepts Practiced

# 3.1 SELECT
Used to retrieve data.

```sql
SELECT * FROM CUSTOMERS;
```

# 3.2 WHERE
Used to filter records.

```sql
SELECT *
FROM SALES
WHERE SALES_AMOUNT > 2000;
```

# 3.3 ORDER BY
Used to sort records.

```sql
SELECT *
FROM SALES
ORDER BY SALES_AMOUNT DESC;
```

# 3.4 Aggregate Functions

```sql
SELECT
SUM(SALES_AMOUNT) AS TOTAL_SALES,
AVG(SALES_AMOUNT) AS AVG_SALES,
MAX(SALES_AMOUNT) AS MAX_SALES,
MIN(SALES_AMOUNT) AS MIN_SALES
FROM SALES;
```

# 3.5 GROUP BY

```sql
SELECT CATEGORY, SUM(SALES_AMOUNT)
FROM SALES
GROUP BY CATEGORY;
```

# 3.6 HAVING

```sql
SELECT CATEGORY, SUM(SALES_AMOUNT)
FROM SALES
GROUP BY CATEGORY
HAVING SUM(SALES_AMOUNT) > 5000;
```

# 3.7 JOIN

```sql
SELECT *
FROM CUSTOMERS C
JOIN SALES S
ON C.CUSTOMER_NAME = S.CUSTOMER_NAME;
```

# 3.8 DISTINCT

```sql
SELECT DISTINCT CATEGORY
FROM SALES;
```

# 3.9 CASE WHEN

```sql
SELECT
ORDER_ID,
SALES_AMOUNT,
CASE
WHEN SALES_AMOUNT > 3000 THEN 'HIGH'
ELSE 'LOW'
END AS SALES_LEVEL
FROM SALES;
```

# 4. Practice Results
The separate SQL practice dataset showed:
- Total Sales: 70,400
- Average Sales: 2,200
- Maximum Sales: 4,200
- Minimum Sales: 600

# 5. Additional Concepts
Other concepts practiced included:
- INSERT, UPDATE and DELETE
- CREATE and ALTER
- Constraints
- Subqueries
- Set Operations
- Views
- Indexes
- Window Functions

# 6. Conclusion
Oracle SQL practice helped develop an understanding of database operations, data retrieval and relational queries.

Note: These SQL exercises used separate practice tables and were not directly connected to the Sample Superstore Power BI dashboard.