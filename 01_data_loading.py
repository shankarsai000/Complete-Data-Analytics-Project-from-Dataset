"""
STUDENT PERFORMANCE ANALYTICS
Step 1: Data Loading and Exploration
================================
Learn how to:
- Load CSV files with Pandas
- Explore data structure
- View basic information
- Get statistical summaries
"""

import pandas as pd
import numpy as np

print("\n" + "="*80)
print("STEP 1: DATA LOADING AND EXPLORATION")
print("="*80 + "\n")

# Load the dataset
df = pd.read_csv('data/Student_Performance.csv')

print("✓ Dataset loaded successfully!\n")

# 1. Basic information
print("1. BASIC INFORMATION:")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"   Column names: {list(df.columns)}")
print(f"   Data types:\n{df.dtypes}\n")

# 2. First few rows
print("2. FIRST 5 ROWS (head):")
print(df.head())
print()

# 3. Last few rows
print("3. LAST 5 ROWS (tail):")
print(df.tail())
print()

# 4. Detailed info
print("4. DETAILED DATA INFO:")
df.info()
print()

# 5. Statistical summary
print("5. STATISTICAL SUMMARY (describe):")
print(df.describe().round(2))
print()

# 6. Check missing values
print("6. MISSING VALUES CHECK:")
print(f"   Total missing values: {df.isnull().sum().sum()}")
if df.isnull().sum().sum() == 0:
    print("   ✓ No missing values - Dataset is complete!")
print()

# 7. Check duplicates
print("7. DUPLICATE RECORDS CHECK:")
print(f"   Total duplicate rows: {df.duplicated().sum()}")
if df.duplicated().sum() == 0:
    print("   ✓ No duplicates - Dataset is clean!")
print()

# 8. Column insights
print("8. COLUMN INSIGHTS:")
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
for col in numeric_cols:
    print(f"\n   {col}:")
    print(f"      Range: {df[col].min():.1f} to {df[col].max():.1f}")
    print(f"      Average: {df[col].mean():.1f}")
    print(f"      Median: {df[col].median():.1f}")

string_cols = df.select_dtypes(include=['object']).columns
for col in string_cols:
    print(f"\n   {col}:")
    print(f"      Values: {df[col].unique().tolist()}")
    print(f"      Distribution: {dict(df[col].value_counts())}")

print("\n" + "="*80)
print("DATA LOADING COMPLETE!")
print("="*80 + "\n")
