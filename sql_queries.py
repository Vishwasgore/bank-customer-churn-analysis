# SQL Queries for Bank Customer Analysis
# This file demonstrates SQL skills for data analysis

import pandas as pd
import sqlite3

print("="*60)
print("SQL ANALYSIS - BANK CUSTOMER DATA")
print("="*60)

# Load data
df = pd.read_csv('Bank Customer Churn Prediction.csv')

# Rename columns to match expected format
df.columns = ['CustomerId', 'CreditScore', 'Geography', 'Gender', 'Age', 'Tenure', 
              'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 
              'EstimatedSalary', 'Exited']

# Create SQLite database in memory
conn = sqlite3.connect(':memory:')
df.to_sql('customers', conn, index=False, if_exists='replace')

print("\n[INFO] Data loaded into SQL database")
print(f"Total records: {len(df)}")

# ============================================
# SQL QUERY 1: Customer Count by Geography
# ============================================
print("\n" + "-"*60)
print("QUERY 1: Customer Distribution by Geography")
print("-"*60)

query1 = """
SELECT 
    Geography,
    COUNT(*) as Total_Customers,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 2) as Percentage
FROM customers
GROUP BY Geography
ORDER BY Total_Customers DESC;
"""

result1 = pd.read_sql_query(query1, conn)
print("\nSQL Query:")
print(query1)
print("\nResult:")
print(result1.to_string(index=False))

# ============================================
# SQL QUERY 2: Average Balance by Gender
# ============================================
print("\n" + "-"*60)
print("QUERY 2: Average Account Balance by Gender")
print("-"*60)

query2 = """
SELECT 
    Gender,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(MIN(Balance), 2) as Min_Balance,
    ROUND(MAX(Balance), 2) as Max_Balance
FROM customers
GROUP BY Gender;
"""

result2 = pd.read_sql_query(query2, conn)
print("\nSQL Query:")
print(query2)
print("\nResult:")
print(result2.to_string(index=False))

# ============================================
# SQL QUERY 3: Churn Rate by Geography
# ============================================
print("\n" + "-"*60)
print("QUERY 3: Churn Analysis by Geography")
print("-"*60)

query3 = """
SELECT 
    Geography,
    COUNT(*) as Total_Customers,
    SUM(Exited) as Churned_Customers,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate_Percent
FROM customers
GROUP BY Geography
ORDER BY Churn_Rate_Percent DESC;
"""

result3 = pd.read_sql_query(query3, conn)
print("\nSQL Query:")
print(query3)
print("\nResult:")
print(result3.to_string(index=False))

# ============================================
# SQL QUERY 4: Active vs Inactive Members
# ============================================
print("\n" + "-"*60)
print("QUERY 4: Active vs Inactive Member Analysis")
print("-"*60)

query4 = """
SELECT 
    CASE 
        WHEN IsActiveMember = 1 THEN 'Active'
        ELSE 'Inactive'
    END as Member_Status,
    COUNT(*) as Total_Customers,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    SUM(Exited) as Churned,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY IsActiveMember;
"""

result4 = pd.read_sql_query(query4, conn)
print("\nSQL Query:")
print(query4)
print("\nResult:")
print(result4.to_string(index=False))

# ============================================
# SQL QUERY 5: Product Holdings Analysis
# ============================================
print("\n" + "-"*60)
print("QUERY 5: Customer Distribution by Number of Products")
print("-"*60)

query5 = """
SELECT 
    NumOfProducts,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(CreditScore), 0) as Avg_Credit_Score,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY NumOfProducts
ORDER BY NumOfProducts;
"""

result5 = pd.read_sql_query(query5, conn)
print("\nSQL Query:")
print(query5)
print("\nResult:")
print(result5.to_string(index=False))

# ============================================
# SQL QUERY 6: Age Group Analysis
# ============================================
print("\n" + "-"*60)
print("QUERY 6: Customer Segmentation by Age Groups")
print("-"*60)

query6 = """
SELECT 
    CASE 
        WHEN Age < 30 THEN '18-29'
        WHEN Age >= 30 AND Age < 40 THEN '30-39'
        WHEN Age >= 40 AND Age < 50 THEN '40-49'
        WHEN Age >= 50 AND Age < 60 THEN '50-59'
        ELSE '60+'
    END as Age_Group,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY Age_Group
ORDER BY 
    CASE 
        WHEN Age < 30 THEN 1
        WHEN Age >= 30 AND Age < 40 THEN 2
        WHEN Age >= 40 AND Age < 50 THEN 3
        WHEN Age >= 50 AND Age < 60 THEN 4
        ELSE 5
    END;
"""

result6 = pd.read_sql_query(query6, conn)
print("\nSQL Query:")
print(query6)
print("\nResult:")
print(result6.to_string(index=False))

# ============================================
# SQL QUERY 7: High-Value Customers
# ============================================
print("\n" + "-"*60)
print("QUERY 7: High-Value Customers (Balance > 100K)")
print("-"*60)

query7 = """
SELECT 
    Geography,
    Gender,
    COUNT(*) as High_Value_Customers,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(CreditScore), 0) as Avg_Credit_Score
FROM customers
WHERE Balance > 100000
GROUP BY Geography, Gender
ORDER BY High_Value_Customers DESC;
"""

result7 = pd.read_sql_query(query7, conn)
print("\nSQL Query:")
print(query7)
print("\nResult:")
print(result7.to_string(index=False))

# ============================================
# SQL QUERY 8: Tenure Analysis
# ============================================
print("\n" + "-"*60)
print("QUERY 8: Customer Retention by Tenure")
print("-"*60)

query8 = """
SELECT 
    Tenure,
    COUNT(*) as Customer_Count,
    SUM(Exited) as Churned,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate,
    ROUND(AVG(Balance), 2) as Avg_Balance
FROM customers
GROUP BY Tenure
ORDER BY Tenure;
"""

result8 = pd.read_sql_query(query8, conn)
print("\nSQL Query:")
print(query8)
print("\nResult:")
print(result8.to_string(index=False))

# ============================================
# SQL QUERY 9: Credit Card Holders Analysis
# ============================================
print("\n" + "-"*60)
print("QUERY 9: Credit Card Holders vs Non-Holders")
print("-"*60)

query9 = """
SELECT 
    CASE 
        WHEN HasCrCard = 1 THEN 'Has Credit Card'
        ELSE 'No Credit Card'
    END as Card_Status,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY HasCrCard;
"""

result9 = pd.read_sql_query(query9, conn)
print("\nSQL Query:")
print(query9)
print("\nResult:")
print(result9.to_string(index=False))

# ============================================
# SQL QUERY 10: Top 20 At-Risk Customers
# ============================================
print("\n" + "-"*60)
print("QUERY 10: Top 20 Customers Most Likely to Churn")
print("-"*60)

query10 = """
SELECT 
    CustomerId,
    Geography,
    Age,
    Balance,
    NumOfProducts,
    IsActiveMember,
    Tenure,
    CreditScore
FROM customers
WHERE Exited = 0 
    AND (IsActiveMember = 0 OR NumOfProducts = 1)
    AND Balance > 0
ORDER BY Balance DESC
LIMIT 20;
"""

result10 = pd.read_sql_query(query10, conn)
print("\nSQL Query:")
print(query10)
print("\nResult:")
print(result10.to_string(index=False))

# ============================================
# SQL QUERY 11: Salary vs Balance Analysis
# ============================================
print("\n" + "-"*60)
print("QUERY 11: Salary Range Analysis")
print("-"*60)

query11 = """
SELECT 
    CASE 
        WHEN EstimatedSalary < 50000 THEN 'Low (<50K)'
        WHEN EstimatedSalary >= 50000 AND EstimatedSalary < 100000 THEN 'Medium (50K-100K)'
        ELSE 'High (>100K)'
    END as Salary_Range,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(NumOfProducts), 2) as Avg_Products,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY Salary_Range
ORDER BY 
    CASE 
        WHEN EstimatedSalary < 50000 THEN 1
        WHEN EstimatedSalary >= 50000 AND EstimatedSalary < 100000 THEN 2
        ELSE 3
    END;
"""

result11 = pd.read_sql_query(query11, conn)
print("\nSQL Query:")
print(query11)
print("\nResult:")
print(result11.to_string(index=False))

# ============================================
# SQL QUERY 12: Overall Summary Statistics
# ============================================
print("\n" + "-"*60)
print("QUERY 12: Overall Bank Summary Statistics")
print("-"*60)

query12 = """
SELECT 
    COUNT(*) as Total_Customers,
    SUM(Exited) as Total_Churned,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Overall_Churn_Rate,
    ROUND(AVG(Age), 1) as Avg_Age,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(CreditScore), 0) as Avg_Credit_Score,
    ROUND(AVG(Tenure), 1) as Avg_Tenure,
    SUM(IsActiveMember) as Active_Members,
    ROUND(SUM(IsActiveMember) * 100.0 / COUNT(*), 2) as Active_Rate
FROM customers;
"""

result12 = pd.read_sql_query(query12, conn)
print("\nSQL Query:")
print(query12)
print("\nResult:")
print(result12.to_string(index=False))

# Save all results to CSV
print("\n" + "="*60)
print("Saving SQL query results...")
print("="*60)

with pd.ExcelWriter('sql_analysis_results.xlsx', engine='openpyxl') as writer:
    result1.to_excel(writer, sheet_name='Geography', index=False)
    result2.to_excel(writer, sheet_name='Gender', index=False)
    result3.to_excel(writer, sheet_name='Churn by Geography', index=False)
    result4.to_excel(writer, sheet_name='Active Status', index=False)
    result5.to_excel(writer, sheet_name='Products', index=False)
    result6.to_excel(writer, sheet_name='Age Groups', index=False)
    result7.to_excel(writer, sheet_name='High Value', index=False)
    result8.to_excel(writer, sheet_name='Tenure', index=False)
    result9.to_excel(writer, sheet_name='Credit Card', index=False)
    result10.to_excel(writer, sheet_name='At Risk', index=False)
    result11.to_excel(writer, sheet_name='Salary', index=False)
    result12.to_excel(writer, sheet_name='Summary', index=False)

print("✓ Saved: sql_analysis_results.xlsx")

# Close connection
conn.close()

print("\n" + "="*60)
print("SQL ANALYSIS COMPLETE!")
print("="*60)
print("\nAll SQL query results have been saved to Excel file.")
print("These queries demonstrate:")
print("  - GROUP BY and aggregations")
print("  - CASE statements for categorization")
print("  - Filtering with WHERE")
print("  - Sorting and limiting results")
print("  - Percentage calculations")
print("  - Multi-column grouping")
