# Bank Customer Segmentation and Risk Analysis
# Data Analyst Project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Set style for better looking plots
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

print("="*60)
print("BANK CUSTOMER SEGMENTATION AND RISK ANALYSIS")
print("="*60)

# ============================================
# STEP 1: LOAD DATA
# ============================================
print("\n[STEP 1] Loading data...")
df = pd.read_csv('Bank Customer Churn Prediction.csv')
print(f"Dataset loaded successfully!")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")

# Rename columns to match expected format
df.columns = ['CustomerId', 'CreditScore', 'Geography', 'Gender', 'Age', 'Tenure', 
              'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 
              'EstimatedSalary', 'Exited']

# ============================================
# STEP 2: DATA EXPLORATION
# ============================================
print("\n[STEP 2] Exploring data...")
print("\nFirst few rows:")
print(df.head())

print("\nColumn names and types:")
print(df.dtypes)

print("\nBasic statistics:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

# ============================================
# STEP 3: DATA CLEANING
# ============================================
print("\n[STEP 3] Cleaning data...")

# Check for duplicates
duplicates = df.duplicated().sum()
print(f"Duplicate rows found: {duplicates}")

# Remove duplicates if any
if duplicates > 0:
    df = df.drop_duplicates()
    print(f"Removed {duplicates} duplicate rows")

# Handle missing values (if any)
if df.isnull().sum().sum() > 0:
    # Fill numeric columns with median
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col].fillna(df[col].median(), inplace=True)
    
    # Fill categorical columns with mode
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        if df[col].isnull().sum() > 0:
            df[col].fillna(df[col].mode()[0], inplace=True)
    
    print("Missing values handled")
else:
    print("No missing values found")

# Create a clean copy
df_clean = df.copy()
print(f"Clean dataset ready with {len(df_clean)} records")

# ============================================
# STEP 4: EXPLORATORY DATA ANALYSIS (EDA)
# ============================================
print("\n[STEP 4] Performing EDA...")

# 4.1 Customer Demographics
print("\n--- Customer Demographics ---")
print(f"\nGender distribution:")
print(df_clean['Gender'].value_counts())

print(f"\nGeography distribution:")
print(df_clean['Geography'].value_counts())

print(f"\nAge statistics:")
print(f"Average age: {df_clean['Age'].mean():.1f} years")
print(f"Youngest customer: {df_clean['Age'].min()} years")
print(f"Oldest customer: {df_clean['Age'].max()} years")

# 4.2 Account Information
print("\n--- Account Information ---")
print(f"\nAverage Balance: ${df_clean['Balance'].mean():,.2f}")
print(f"Average Credit Score: {df_clean['CreditScore'].mean():.0f}")
print(f"Average Tenure: {df_clean['Tenure'].mean():.1f} years")

print(f"\nNumber of Products distribution:")
print(df_clean['NumOfProducts'].value_counts().sort_index())

print(f"\nActive Members: {df_clean['IsActiveMember'].sum()} ({df_clean['IsActiveMember'].mean()*100:.1f}%)")

# 4.3 Churn Analysis
print("\n--- Churn Analysis ---")
churn_rate = df_clean['Exited'].mean() * 100
print(f"Overall Churn Rate: {churn_rate:.2f}%")
print(f"Churned customers: {df_clean['Exited'].sum()}")
print(f"Retained customers: {len(df_clean) - df_clean['Exited'].sum()}")

# ============================================
# STEP 5: VISUALIZATIONS
# ============================================
print("\n[STEP 5] Creating visualizations...")

# 5.1 Age Distribution
plt.figure(figsize=(10, 6))
plt.hist(df_clean['Age'], bins=20, color='skyblue', edgecolor='black')
plt.xlabel('Age')
plt.ylabel('Number of Customers')
plt.title('Customer Age Distribution')
plt.savefig('age_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: age_distribution.png")

# 5.2 Churn by Geography
plt.figure(figsize=(10, 6))
churn_by_geo = df_clean.groupby('Geography')['Exited'].mean() * 100
churn_by_geo.plot(kind='bar', color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
plt.xlabel('Geography')
plt.ylabel('Churn Rate (%)')
plt.title('Churn Rate by Geography')
plt.xticks(rotation=0)
plt.savefig('churn_by_geography.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: churn_by_geography.png")

# 5.3 Balance Distribution by Churn
plt.figure(figsize=(10, 6))
df_clean.boxplot(column='Balance', by='Exited')
plt.xlabel('Exited (0=No, 1=Yes)')
plt.ylabel('Balance ($)')
plt.title('Account Balance Distribution by Churn Status')
plt.suptitle('')
plt.savefig('balance_by_churn.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: balance_by_churn.png")

# 5.4 Correlation Heatmap
plt.figure(figsize=(12, 8))
numeric_cols = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 
                'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Exited']
correlation = df_clean[numeric_cols].corr()
sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: correlation_heatmap.png")

# 5.5 Active vs Inactive Members
plt.figure(figsize=(10, 6))
activity_churn = df_clean.groupby('IsActiveMember')['Exited'].mean() * 100
activity_churn.plot(kind='bar', color=['#E74C3C', '#2ECC71'])
plt.xlabel('Active Member (0=No, 1=Yes)')
plt.ylabel('Churn Rate (%)')
plt.title('Churn Rate: Active vs Inactive Members')
plt.xticks(rotation=0)
plt.savefig('churn_by_activity.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: churn_by_activity.png")

# 5.6 Number of Products vs Churn
plt.figure(figsize=(10, 6))
products_churn = df_clean.groupby('NumOfProducts')['Exited'].mean() * 100
products_churn.plot(kind='bar', color='coral')
plt.xlabel('Number of Products')
plt.ylabel('Churn Rate (%)')
plt.title('Churn Rate by Number of Products')
plt.xticks(rotation=0)
plt.savefig('churn_by_products.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: churn_by_products.png")

# ============================================
# STEP 6: CUSTOMER SEGMENTATION
# ============================================
print("\n[STEP 6] Performing Customer Segmentation...")

# Create features for segmentation
segmentation_features = df_clean[['Balance', 'NumOfProducts', 'IsActiveMember', 'Tenure']].copy()

# Standardize features
scaler = StandardScaler()
features_scaled = scaler.fit_transform(segmentation_features)

# Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df_clean['Segment'] = kmeans.fit_predict(features_scaled)

# Analyze segments
print("\n--- Customer Segments ---")
for segment in range(3):
    segment_data = df_clean[df_clean['Segment'] == segment]
    print(f"\nSegment {segment}:")
    print(f"  Size: {len(segment_data)} customers ({len(segment_data)/len(df_clean)*100:.1f}%)")
    print(f"  Avg Balance: ${segment_data['Balance'].mean():,.2f}")
    print(f"  Avg Products: {segment_data['NumOfProducts'].mean():.2f}")
    print(f"  Active Rate: {segment_data['IsActiveMember'].mean()*100:.1f}%")
    print(f"  Churn Rate: {segment_data['Exited'].mean()*100:.1f}%")

# Rename segments based on characteristics
def label_segment(row):
    if row['Balance'] > 100000 and row['NumOfProducts'] >= 2:
        return 'High-Value'
    elif row['IsActiveMember'] == 0 or row['NumOfProducts'] == 1:
        return 'At-Risk'
    else:
        return 'Growing'

df_clean['Segment_Label'] = df_clean.apply(label_segment, axis=1)

print("\n--- Labeled Segments ---")
print(df_clean['Segment_Label'].value_counts())

# Visualize segments
plt.figure(figsize=(10, 6))
segment_counts = df_clean['Segment_Label'].value_counts()
colors = ['#2ECC71', '#E74C3C', '#F39C12']
plt.pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
plt.title('Customer Segmentation Distribution')
plt.savefig('customer_segments.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: customer_segments.png")

# ============================================
# STEP 7: CHURN PREDICTION MODEL
# ============================================
print("\n[STEP 7] Building Churn Prediction Model...")

# Prepare features for modeling
model_features = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 
                  'HasCrCard', 'IsActiveMember', 'EstimatedSalary']

# Encode categorical variables
df_model = df_clean.copy()
df_model['Gender_Encoded'] = df_model['Gender'].map({'Male': 1, 'Female': 0})
df_model['Geography_France'] = (df_model['Geography'] == 'France').astype(int)
df_model['Geography_Germany'] = (df_model['Geography'] == 'Germany').astype(int)
df_model['Geography_Spain'] = (df_model['Geography'] == 'Spain').astype(int)

# Add encoded features
model_features.extend(['Gender_Encoded', 'Geography_France', 'Geography_Germany', 'Geography_Spain'])

X = df_model[model_features]
y = df_model['Exited']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Logistic Regression model
model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy*100:.2f}%")

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

# Feature importance
feature_importance = pd.DataFrame({
    'Feature': model_features,
    'Importance': abs(model.coef_[0])
}).sort_values('Importance', ascending=False)

print("\nTop 5 Important Features:")
print(feature_importance.head())

# Visualize confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Churn Prediction - Confusion Matrix')
plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Saved: confusion_matrix.png")

# Add churn probability to dataframe
df_clean['Churn_Probability'] = model.predict_proba(X)[:, 1]

# ============================================
# STEP 8: KEY INSIGHTS AND RECOMMENDATIONS
# ============================================
print("\n" + "="*60)
print("KEY INSIGHTS AND BUSINESS RECOMMENDATIONS")
print("="*60)

print("\n1. CHURN ANALYSIS:")
print(f"   - Overall churn rate is {churn_rate:.2f}%")
print(f"   - Germany has highest churn rate: {df_clean[df_clean['Geography']=='Germany']['Exited'].mean()*100:.1f}%")
print(f"   - Inactive members churn at {df_clean[df_clean['IsActiveMember']==0]['Exited'].mean()*100:.1f}% vs {df_clean[df_clean['IsActiveMember']==1]['Exited'].mean()*100:.1f}% for active")

print("\n2. HIGH-VALUE CUSTOMERS:")
high_value = df_clean[df_clean['Segment_Label'] == 'High-Value']
print(f"   - {len(high_value)} customers ({len(high_value)/len(df_clean)*100:.1f}%)")
print(f"   - Average balance: ${high_value['Balance'].mean():,.2f}")
print(f"   - Churn rate: {high_value['Exited'].mean()*100:.1f}%")

print("\n3. AT-RISK CUSTOMERS:")
at_risk = df_clean[df_clean['Segment_Label'] == 'At-Risk']
print(f"   - {len(at_risk)} customers ({len(at_risk)/len(df_clean)*100:.1f}%)")
print(f"   - Churn rate: {at_risk['Exited'].mean()*100:.1f}%")
print(f"   - Mostly single product holders and inactive members")

print("\n4. PRODUCT INSIGHTS:")
print(f"   - Customers with 3-4 products have higher churn")
print(f"   - Single product customers: {(df_clean['NumOfProducts']==1).sum()} ({(df_clean['NumOfProducts']==1).mean()*100:.1f}%)")

print("\n5. BUSINESS RECOMMENDATIONS:")
print("   ✓ Focus retention campaigns on Germany region")
print("   ✓ Re-engage inactive members with personalized offers")
print("   ✓ Cross-sell second product to single-product customers")
print("   ✓ Monitor customers with churn probability > 50%")
print("   ✓ Offer loyalty programs to high-value customers")

# Identify top at-risk customers
top_risk = df_clean.nlargest(10, 'Churn_Probability')[['CustomerId', 'Age', 'Geography', 
                                                         'Balance', 'NumOfProducts', 
                                                         'IsActiveMember', 'Churn_Probability']]
print("\n6. TOP 10 AT-RISK CUSTOMERS (for immediate action):")
print(top_risk.to_string(index=False))

# Save final dataset with segments and predictions
df_clean.to_csv('customer_analysis_results.csv', index=False)
print("\n✓ Saved: customer_analysis_results.csv")

print("\n" + "="*60)
print("ANALYSIS COMPLETE!")
print("="*60)
print("\nAll visualizations and results have been saved.")
print("Check the generated PNG files and CSV for detailed insights.")
