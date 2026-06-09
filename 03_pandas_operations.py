"""
STUDENT PERFORMANCE ANALYTICS
Step 3: Pandas Operations
=======================
Learn how to:
- Select columns
- Filter rows
- Sort data
- Group and aggregate
"""

import pandas as pd
import numpy as np

print("\n" + "="*80)
print("STEP 3: PANDAS OPERATIONS")
print("="*80 + "\n")

# Load data
df = pd.read_csv('data/Student_Performance.csv')

# ============================================================================
# 1. COLUMN SELECTION
# ============================================================================
print("1. COLUMN SELECTION\n")

# Single column
performance = df['Performance Index']
print(f"Single column (Performance Index):")
print(f"   Type: {type(performance).__name__}")
print(f"   First 5 values:\n{performance.head()}\n")

# Multiple columns
subset = df[['Hours Studied', 'Sleep Hours', 'Performance Index']]
print(f"Multiple columns:")
print(f"   Shape: {subset.shape}")
print(subset.head())
print()

# ============================================================================
# 2. ROW FILTERING
# ============================================================================
print("\n2. ROW FILTERING\n")

# Single condition
high_performers = df[df['Performance Index'] >= 75]
print(f"High Performers (Score ≥ 75):")
print(f"   Count: {len(high_performers)} out of {len(df)}")
print(f"   Percentage: {len(high_performers)/len(df)*100:.1f}%\n")
print(high_performers.head())
print()

# Low performers
low_performers = df[df['Performance Index'] < 40]
print(f"Low Performers (Score < 40):")
print(f"   Count: {len(low_performers)} out of {len(df)}")
print(f"   Percentage: {len(low_performers)/len(df)*100:.1f}%\n")

# ============================================================================
# 3. MULTIPLE CONDITIONS
# ============================================================================
print("\n3. MULTIPLE CONDITIONS\n")

# High study hours but low performance (need help)
struggling = df[(df['Hours Studied'] >= 7) & (df['Performance Index'] < 50)]
print(f"Struggling Students (Study ≥ 7h BUT Score < 50):")
print(f"   Count: {len(struggling)}")
if len(struggling) > 0:
    print(struggling[['Hours Studied', 'Sleep Hours', 'Performance Index']].head())
print()

# Good sleep and good performance (success factors)
well_rested = df[(df['Sleep Hours'] >= 8) & (df['Performance Index'] >= 80)]
print(f"Well-Rested High Achievers (Sleep ≥ 8h AND Score ≥ 80):")
print(f"   Count: {len(well_rested)}")
if len(well_rested) > 0:
    print(well_rested[['Sleep Hours', 'Performance Index']].head())
print()

# ============================================================================
# 4. SORTING
# ============================================================================
print("\n4. SORTING\n")

# Sort ascending
print("Top 5 Performers (sorted by Performance - Descending):")
top_performers = df.sort_values('Performance Index', ascending=False).head(5)
print(top_performers[['Hours Studied', 'Previous Scores', 'Performance Index']])
print()

# Sort by multiple columns
print("Sorted by Previous Scores (desc) then Performance (desc):")
sorted_data = df.sort_values(
    by=['Previous Scores', 'Performance Index'],
    ascending=[False, False]
).head(5)
print(sorted_data[['Previous Scores', 'Performance Index']])
print()

# ============================================================================
# 5. GROUPBY OPERATIONS
# ============================================================================
print("\n5. GROUPBY OPERATIONS\n")

# Create performance categories
df['Performance_Grade'] = pd.cut(
    df['Performance Index'],
    bins=[0, 40, 60, 75, 100],
    labels=['Poor', 'Average', 'Good', 'Excellent']
)

df['Study_Category'] = pd.cut(
    df['Hours Studied'],
    bins=[0, 3, 5, 7, 10],
    labels=['Low', 'Moderate', 'High', 'Very High']
)

df['Sleep_Category'] = pd.cut(
    df['Sleep Hours'],
    bins=[0, 5, 7, 9, 12],
    labels=['Poor', 'Normal', 'Good', 'Excellent']
)

# Group by study category
print("Average Performance by Study Hours:")
study_perf = df.groupby('Study_Category', observed=True)['Performance Index'].agg([
    'count', 'mean', 'std', 'min', 'max'
]).round(2)
print(study_perf)
print()

# Group by sleep category
print("Average Performance by Sleep Hours:")
sleep_perf = df.groupby('Sleep_Category', observed=True)['Performance Index'].agg([
    'count', 'mean', 'std'
]).round(2)
print(sleep_perf)
print()

# ============================================================================
# 6. AGGREGATION
# ============================================================================
print("\n6. AGGREGATION\n")

# Multiple aggregations
print("Comprehensive Analysis by Extracurricular Participation:")
activities_analysis = df.groupby('Extracurricular Activities').agg({
    'Hours Studied': 'mean',
    'Sleep Hours': 'mean',
    'Previous Scores': 'mean',
    'Performance Index': 'mean'
}).round(2)
print(activities_analysis)
print()

# ============================================================================
# 7. CORRELATION
# ============================================================================
print("\n7. CORRELATION ANALYSIS\n")

# Select numeric columns
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
correlation_matrix = df[numeric_cols].corr()

print("Correlation with Performance Index:")
perf_corr = correlation_matrix['Performance Index'].sort_values(ascending=False)
print(perf_corr)
print()

# ============================================================================
# 8. UNIQUE VALUES AND VALUE COUNTS
# ============================================================================
print("\n8. UNIQUE VALUES AND COUNTS\n")

print("Extracurricular Activities Distribution:")
print(df['Extracurricular Activities'].value_counts())
print()

print("Performance Grade Distribution:")
print(df['Performance_Grade'].value_counts().sort_index())
print()

# ============================================================================
# 9. BASIC STATISTICS
# ============================================================================
print("\n9. BASIC STATISTICS\n")

print("Performance Statistics:")
print(f"   Total Students: {len(df)}")
print(f"   Average Performance: {df['Performance Index'].mean():.2f}")
print(f"   Median Performance: {df['Performance Index'].median():.2f}")
print(f"   Std Dev: {df['Performance Index'].std():.2f}")
print(f"   Range: {df['Performance Index'].min():.0f} to {df['Performance Index'].max():.0f}\n")

print("="*80)
print("PANDAS OPERATIONS COMPLETE!")
print("="*80 + "\n")
