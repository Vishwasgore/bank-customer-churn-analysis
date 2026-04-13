# Project Explanation - Bank Customer Segmentation and Risk Analysis

## What This Project Does

This project analyzes bank customer data to help the bank understand their customers better and make smart business decisions. Think of it as a health checkup for the bank's customer base.

## Step-by-Step Breakdown

### 1. Data Cleaning
First, I cleaned the data by:
- Checking for missing values
- Removing duplicate records
- Making sure all data types are correct

This is important because dirty data leads to wrong insights.

### 2. Exploratory Data Analysis (EDA)
I explored the data to understand:
- Who are the customers? (age, gender, location)
- What do they have? (balance, products, credit cards)
- How active are they? (active members, tenure)
- Who is leaving? (churn analysis)

### 3. SQL Analysis
I wrote SQL queries to answer business questions like:
- Which geography has the most customers?
- What's the average balance by gender?
- Which customer groups have high churn rates?
- Who are the high-value customers?

SQL is important because most banks store data in databases, and SQL is how you query them.

### 4. Customer Segmentation
I divided customers into 3 groups:
- **High-Value**: Customers with high balance and multiple products
- **At-Risk**: Inactive customers or those with only 1 product
- **Growing**: Active customers with potential for more products

This helps the bank target different groups with different strategies.

### 5. Churn Prediction
I built a simple machine learning model (Logistic Regression) to predict which customers might leave the bank. This helps the bank take action before losing customers.

### 6. Visualizations
I created charts to make the insights easy to understand:
- Age distribution
- Churn rates by geography
- Balance distribution
- Correlation heatmap
- Customer segments

### 7. Business Recommendations
Based on the analysis, I provided actionable recommendations:
- Focus on retaining customers in Germany (high churn)
- Re-engage inactive members
- Cross-sell products to single-product customers
- Monitor high-risk customers

## Key Skills Demonstrated

1. **Python Programming**: Data manipulation with Pandas, NumPy
2. **SQL**: Writing queries for business analysis
3. **Data Visualization**: Creating meaningful charts
4. **Machine Learning**: Basic predictive modeling
5. **Business Thinking**: Translating data into actionable insights

## Why This Project Matters for Banking

Banks need to:
- Retain existing customers (cheaper than acquiring new ones)
- Identify high-value customers for premium services
- Cross-sell products to increase revenue
- Reduce churn to maintain profitability

This project shows how data analysis can help achieve these goals.

## What I Learned

- How to handle real-world messy data
- Writing SQL queries for business questions
- Customer segmentation techniques
- Building simple ML models
- Presenting insights in a business-friendly way

## Files in This Project

- `analysis.py` - Main Python code for analysis
- `sql_queries.py` - SQL queries for data analysis
- `README.md` - Project overview and setup
- `requirements.txt` - Python libraries needed
- `Bank Customer Churn Prediction.csv` - Dataset used

## How to Present This in Interview

When discussing this project:
1. Start with the business problem (customer churn)
2. Explain your approach (data cleaning → EDA → segmentation → prediction)
3. Highlight key insights (Germany churn, inactive members)
4. Show business recommendations
5. Mention tools used (Python, SQL, ML)

Focus on the "why" not just the "what" - why did you do each step, why does it matter to the business.
