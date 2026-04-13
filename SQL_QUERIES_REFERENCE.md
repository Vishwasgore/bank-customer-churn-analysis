# SQL Queries Reference Guide

This document contains all SQL queries used in the project with explanations. Use this as a quick reference for interviews.

## Query 1: Customer Distribution by Geography
**Business Question:** How are our customers distributed across different regions?

```sql
SELECT 
    Geography,
    COUNT(*) as Total_Customers,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 2) as Percentage
FROM customers
GROUP BY Geography
ORDER BY Total_Customers DESC;
```

**Key Concepts:**
- GROUP BY for aggregation
- Subquery for percentage calculation
- ORDER BY for sorting

**Expected Output:**
- France: ~5000 customers (50%)
- Germany: ~2500 customers (25%)
- Spain: ~2500 customers (25%)

---

## Query 2: Average Balance by Gender
**Business Question:** Is there a difference in account balance between male and female customers?

```sql
SELECT 
    Gender,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(MIN(Balance), 2) as Min_Balance,
    ROUND(MAX(Balance), 2) as Max_Balance
FROM customers
GROUP BY Gender;
```

**Key Concepts:**
- Multiple aggregation functions (AVG, MIN, MAX, COUNT)
- ROUND for formatting numbers
- GROUP BY single column

**Insight:** Shows if gender affects banking behavior

---

## Query 3: Churn Rate by Geography
**Business Question:** Which region has the highest customer churn?

```sql
SELECT 
    Geography,
    COUNT(*) as Total_Customers,
    SUM(Exited) as Churned_Customers,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate_Percent
FROM customers
GROUP BY Geography
ORDER BY Churn_Rate_Percent DESC;
```

**Key Concepts:**
- SUM for counting churned customers (Exited = 1)
- Percentage calculation
- ORDER BY DESC to find highest churn

**Expected Finding:** Germany typically has highest churn rate

---

## Query 4: Active vs Inactive Members
**Business Question:** How does member activity affect churn?

```sql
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
```

**Key Concepts:**
- CASE statement for conditional logic
- Multiple metrics in one query
- GROUP BY with CASE

**Insight:** Inactive members have much higher churn rates

---

## Query 5: Product Holdings Analysis
**Business Question:** How does number of products relate to churn?

```sql
SELECT 
    NumOfProducts,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(CreditScore), 0) as Avg_Credit_Score,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY NumOfProducts
ORDER BY NumOfProducts;
```

**Key Concepts:**
- Analyzing relationship between variables
- Multiple aggregations
- ORDER BY for logical sequence

**Insight:** Customers with 3-4 products have higher churn (surprising finding!)

---

## Query 6: Age Group Segmentation
**Business Question:** Which age groups are most valuable and most at risk?

```sql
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
```

**Key Concepts:**
- Complex CASE statements for bucketing
- Custom ORDER BY with CASE
- Age segmentation technique

**Insight:** Middle-aged customers (40-50) have higher churn

---

## Query 7: High-Value Customers
**Business Question:** Who are our high-value customers and where are they located?

```sql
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
```

**Key Concepts:**
- WHERE clause for filtering
- Multi-column GROUP BY
- Defining high-value threshold

**Business Use:** Target premium services to these customers

---

## Query 8: Tenure Analysis
**Business Question:** Does customer tenure affect churn rate?

```sql
SELECT 
    Tenure,
    COUNT(*) as Customer_Count,
    SUM(Exited) as Churned,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate,
    ROUND(AVG(Balance), 2) as Avg_Balance
FROM customers
GROUP BY Tenure
ORDER BY Tenure;
```

**Key Concepts:**
- Analyzing time-based patterns
- Churn rate calculation by tenure
- Identifying loyalty patterns

**Insight:** Helps understand customer lifecycle

---

## Query 9: Credit Card Holders Analysis
**Business Question:** Do credit card holders behave differently?

```sql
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
```

**Key Concepts:**
- Binary variable analysis
- Product penetration analysis
- CASE for readability

**Business Use:** Cross-selling opportunities

---

## Query 10: Top At-Risk Customers
**Business Question:** Which high-value customers are at risk of churning?

```sql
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
```

**Key Concepts:**
- Complex WHERE conditions with AND/OR
- LIMIT for top N results
- Multiple filtering criteria

**Business Use:** Immediate action list for retention team

---

## Query 11: Salary Range Analysis
**Business Question:** How does income level affect banking behavior?

```sql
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
```

**Key Concepts:**
- Income segmentation
- Multi-level CASE statements
- Custom ordering

**Insight:** Income vs product holdings relationship

---

## Query 12: Overall Summary Statistics
**Business Question:** What's the overall health of our customer base?

```sql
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
```

**Key Concepts:**
- No GROUP BY (aggregate entire table)
- Multiple KPIs in single query
- Dashboard-ready metrics

**Business Use:** Executive summary report

---

## SQL Skills Demonstrated

### Basic Skills
- SELECT statements
- WHERE filtering
- ORDER BY sorting
- LIMIT for top N

### Intermediate Skills
- GROUP BY aggregation
- Multiple aggregation functions (COUNT, SUM, AVG, MIN, MAX)
- CASE statements
- Subqueries
- ROUND for formatting

### Advanced Skills
- Complex CASE logic
- Multi-column GROUP BY
- Percentage calculations
- Custom ordering with CASE
- Combining multiple conditions (AND/OR)

### Business Analysis Skills
- Churn rate calculation
- Customer segmentation
- KPI definition
- Actionable insights generation

---

## Interview Tips for SQL Questions

1. **Explain your thought process**: "First, I need to group by geography, then calculate the churn rate using SUM and COUNT..."

2. **Mention optimization**: "For large datasets, I would add indexes on Geography and Exited columns"

3. **Discuss alternatives**: "I could also use a window function here, but GROUP BY is more readable"

4. **Connect to business**: "This query helps the marketing team identify which regions need retention campaigns"

5. **Be ready to modify**: Interviewer might ask "What if we want to see this by month?" - be ready to add date grouping

6. **Know your aggregations**:
   - COUNT(*): Total rows
   - COUNT(column): Non-null values
   - SUM(column): Total of values
   - AVG(column): Average
   - MIN/MAX: Extremes

7. **Practice writing on whiteboard**: SQL syntax without autocomplete!
