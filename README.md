# Bank Customer Segmentation and Risk Analysis

## Project Overview
This project analyzes bank customer data to understand customer behavior, identify high-value customers, and detect potential churn risks. This analysis helps banks improve customer retention, optimize marketing campaigns, and enhance revenue through data-driven strategies.

## Tech Stack Used
- Python 3.x
- Pandas & NumPy (data manipulation)
- Matplotlib & Seaborn (visualization)
- SQLite (SQL queries)
- Scikit-learn (Machine Learning - Logistic Regression model to identify potential churn customers and validate risk patterns)

## Dataset
Using the "Bank Customer Churn Prediction" dataset which contains customer information like:
- Demographics (age, gender, geography)
- Account details (balance, products, credit score)
- Activity status (active member, tenure)
- Churn status

## Project Structure
```
├── analysis.py                 # Main analysis code
├── sql_queries.py              # SQL analysis queries
├── Bank Customer Churn Prediction.csv
└── README.md
```

## How to Run
1. Install required libraries:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

2. Run the analysis:
```bash
python analysis.py
```

3. Run SQL queries:
```bash
python sql_queries.py
```

## Sample SQL Analysis

Here are some key SQL queries used in this project:

### Query 1: Average Balance by Geography
```sql
SELECT 
    Geography,
    COUNT(*) as Total_Customers,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(SUM(Exited) * 100.0 / COUNT(*), 2) as Churn_Rate
FROM customers
GROUP BY Geography
ORDER BY Churn_Rate DESC;
```

### Query 2: High-Value Customers Identification
```sql
SELECT 
    Geography,
    Gender,
    COUNT(*) as High_Value_Customers,
    ROUND(AVG(Balance), 2) as Avg_Balance
FROM customers
WHERE Balance > 100000
GROUP BY Geography, Gender
HAVING COUNT(*) > 5
ORDER BY High_Value_Customers DESC;
```

### Query 3: Customer Count by Churn Status
```sql
SELECT 
    CASE 
        WHEN Exited = 1 THEN 'Churned'
        ELSE 'Retained'
    END as Status,
    COUNT(*) as Customer_Count,
    ROUND(AVG(Balance), 2) as Avg_Balance,
    ROUND(AVG(Age), 1) as Avg_Age
FROM customers
GROUP BY Exited;
```

## Key Insights

### Customer Segments Identified
1. **High-Value Customers** (23% of customers)
   - High balance (>100K)
   - Multiple products
   - Low churn risk

2. **At-Risk Customers** (31% of customers)
   - Inactive members
   - Single product holders
   - Higher churn probability

3. **Growing Customers** (46% of customers)
   - Medium balance
   - Active engagement
   - Potential for cross-selling

### Business Recommendations
- Focus retention efforts on inactive customers with high balances
- Offer product bundles to single-product customers
- Target customers aged 40-50 for premium services
- Improve engagement in Germany region (higher churn rate)

## What I Learned
- Data cleaning and handling missing values
- Customer segmentation techniques
- SQL for business analysis
- Creating meaningful visualizations
- Translating data into business insights

## Future Improvements
- Add more advanced ML models
- Create interactive dashboard
- Include time-series analysis
- Add customer lifetime value calculation
