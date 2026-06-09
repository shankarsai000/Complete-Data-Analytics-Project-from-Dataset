"""
STUDENT PERFORMANCE ANALYTICS
Step 5: Data Visualization
=========================
Learn how to:
- Create various chart types
- Customize visualizations
- Save charts in different formats
- Create dashboards
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

print("\n" + "="*80)
print("STEP 5: DATA VISUALIZATION")
print("="*80 + "\n")

# Create images directory if it doesn't exist
os.makedirs('images', exist_ok=True)

# Load data
df = pd.read_csv('data/Student_Performance.csv')

# Create categories for analysis
df['Study_Category'] = pd.cut(
    df['Hours Studied'],
    bins=[0, 3, 5, 7, 10],
    labels=['Low (0-3)', 'Moderate (3-5)', 'High (5-7)', 'Very High (7+)']
)

df['Performance_Grade'] = pd.cut(
    df['Performance Index'],
    bins=[0, 40, 60, 75, 100],
    labels=['Poor (<40)', 'Average (40-60)', 'Good (60-75)', 'Excellent (75+)']
)

df['Sleep_Category'] = pd.cut(
    df['Sleep Hours'],
    bins=[0, 5, 7, 9, 12],
    labels=['Poor (<5)', 'Normal (5-7)', 'Good (7-9)', 'Excellent (9+)']
)

# ============================================================================
# 1. LINE CHART
# ============================================================================
print("1. Creating Line Chart...")

df_sorted = df.sort_values('Hours Studied')
plt.figure(figsize=(12, 6))
plt.plot(df_sorted['Hours Studied'], df_sorted['Performance Index'], 
         marker='o', linestyle='-', linewidth=2, markersize=6, alpha=0.6)
plt.title('Student Performance vs Study Hours', fontsize=14, fontweight='bold')
plt.xlabel('Hours Studied', fontsize=12)
plt.ylabel('Performance Index', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('images/01_line_chart_performance_vs_study.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/01_line_chart_performance_vs_study.png\n")
plt.close()

# ============================================================================
# 2. BAR CHART
# ============================================================================
print("2. Creating Bar Chart...")

study_perf_avg = df.groupby('Study_Category', observed=True)['Performance Index'].mean().sort_values()
plt.figure(figsize=(10, 6))
bars = plt.bar(range(len(study_perf_avg)), study_perf_avg.values,
              color=['#FF6B6B', '#FFA500', '#4ECDC4', '#45B7D1'], alpha=0.8, edgecolor='black')
plt.xticks(range(len(study_perf_avg)), study_perf_avg.index, fontsize=11)
plt.title('Average Performance by Study Hours Category', fontsize=14, fontweight='bold')
plt.xlabel('Study Hours Category', fontsize=12)
plt.ylabel('Average Performance Index', fontsize=12)
plt.ylim(0, 100)

# Add value labels
for bar, value in zip(bars, study_perf_avg.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f'{value:.1f}', ha='center', va='bottom', fontweight='bold')

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('images/02_bar_chart_study_categories.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/02_bar_chart_study_categories.png\n")
plt.close()

# ============================================================================
# 3. HISTOGRAM
# ============================================================================
print("3. Creating Histogram...")

plt.figure(figsize=(10, 6))
plt.hist(df['Performance Index'], bins=20, color='#3498db', alpha=0.7, edgecolor='black')
plt.title('Distribution of Student Performance', fontsize=14, fontweight='bold')
plt.xlabel('Performance Index', fontsize=12)
plt.ylabel('Number of Students', fontsize=12)

mean_perf = df['Performance Index'].mean()
median_perf = df['Performance Index'].median()
plt.axvline(mean_perf, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean_perf:.1f}')
plt.axvline(median_perf, color='green', linestyle='--', linewidth=2, label=f'Median: {median_perf:.1f}')

plt.legend(fontsize=11)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('images/03_histogram_performance_distribution.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/03_histogram_performance_distribution.png\n")
plt.close()

# ============================================================================
# 4. SCATTER PLOT
# ============================================================================
print("4. Creating Scatter Plot...")

plt.figure(figsize=(10, 6))
scatter = plt.scatter(df['Sleep Hours'], df['Performance Index'],
                     s=100, alpha=0.6, c=df['Hours Studied'],
                     cmap='viridis', edgecolors='black', linewidth=0.5)
plt.colorbar(scatter, label='Hours Studied')
plt.title('Performance vs Sleep Hours (colored by Study Hours)', fontsize=14, fontweight='bold')
plt.xlabel('Sleep Hours', fontsize=12)
plt.ylabel('Performance Index', fontsize=12)
plt.grid(True, alpha=0.3)

correlation = df['Sleep Hours'].corr(df['Performance Index'])
plt.text(0.05, 0.95, f'Correlation: {correlation:.3f}',
        transform=plt.gca().transAxes, fontsize=11,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('images/04_scatter_sleep_performance.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/04_scatter_sleep_performance.png\n")
plt.close()

# ============================================================================
# 5. PIE CHART
# ============================================================================
print("5. Creating Pie Chart...")

grade_counts = df['Performance_Grade'].value_counts()
colors = ['#FF6B6B', '#FFA500', '#4ECDC4', '#45B7D1']
plt.figure(figsize=(10, 7))
plt.pie(grade_counts.values, labels=grade_counts.index, autopct='%1.1f%%',
        colors=colors, startangle=90,
        textprops={'fontsize': 11, 'weight': 'bold'})
plt.title('Distribution of Performance Grades', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('images/05_pie_chart_grade_distribution.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/05_pie_chart_grade_distribution.png\n")
plt.close()

# ============================================================================
# 6. BOX PLOT
# ============================================================================
print("6. Creating Box Plot...")

box_data = [df[df['Study_Category'] == cat]['Performance Index'].dropna()
           for cat in ['Low (0-3)', 'Moderate (3-5)', 'High (5-7)', 'Very High (7+)']]

plt.figure(figsize=(12, 6))
bp = plt.boxplot(box_data, tick_labels=['Low (0-3)', 'Moderate (3-5)', 'High (5-7)', 'Very High (7+)'],
                patch_artist=True, notch=True)

colors_box = ['#FF6B6B', '#FFA500', '#4ECDC4', '#45B7D1']
for patch, color in zip(bp['boxes'], colors_box):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

plt.title('Performance Distribution by Study Hours Category', fontsize=14, fontweight='bold')
plt.xlabel('Study Hours Category', fontsize=12)
plt.ylabel('Performance Index', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('images/06_boxplot_study_categories.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/06_boxplot_study_categories.png\n")
plt.close()

# ============================================================================
# 7. DASHBOARD (4 Charts Combined)
# ============================================================================
print("7. Creating Comprehensive Dashboard...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Student Performance Analytics Dashboard', fontsize=16, fontweight='bold', y=1.00)

# Plot 1: Scatter
axes[0, 0].scatter(df['Hours Studied'], df['Performance Index'], alpha=0.6, s=60, color='#3498db')
axes[0, 0].set_title('Study Hours vs Performance', fontweight='bold')
axes[0, 0].set_xlabel('Hours Studied')
axes[0, 0].set_ylabel('Performance Index')
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Histogram
axes[0, 1].hist(df['Performance Index'], bins=15, color='#2ecc71', alpha=0.7, edgecolor='black')
axes[0, 1].set_title('Performance Distribution', fontweight='bold')
axes[0, 1].set_xlabel('Performance Index')
axes[0, 1].set_ylabel('Frequency')
axes[0, 1].grid(axis='y', alpha=0.3)

# Plot 3: Sleep vs Performance
axes[1, 0].scatter(df['Sleep Hours'], df['Performance Index'], alpha=0.6, s=60, color='#e74c3c')
axes[1, 0].set_title('Sleep Hours vs Performance', fontweight='bold')
axes[1, 0].set_xlabel('Sleep Hours')
axes[1, 0].set_ylabel('Performance Index')
axes[1, 0].grid(True, alpha=0.3)

# Plot 4: Bar chart
study_avg = df.groupby('Study_Category', observed=True)['Performance Index'].mean()
axes[1, 1].bar(range(len(study_avg)), study_avg.values,
              color=['#FF6B6B', '#FFA500', '#4ECDC4', '#45B7D1'])
axes[1, 1].set_xticks(range(len(study_avg)))
axes[1, 1].set_xticklabels(study_avg.index, rotation=45, ha='right')
axes[1, 1].set_title('Average Performance by Study Category', fontweight='bold')
axes[1, 1].set_ylabel('Average Performance')
axes[1, 1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('images/07_dashboard_comprehensive.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/07_dashboard_comprehensive.png\n")
plt.close()

# ============================================================================
# 8. CORRELATION HEATMAP
# ============================================================================
print("8. Creating Correlation Heatmap...")

numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
correlation_matrix = df[numeric_cols].corr()

plt.figure(figsize=(8, 6))
plt.imshow(correlation_matrix, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
plt.colorbar(label='Correlation')
plt.xticks(range(len(correlation_matrix.columns)), correlation_matrix.columns, rotation=45, ha='right')
plt.yticks(range(len(correlation_matrix.columns)), correlation_matrix.columns)
plt.title('Correlation Matrix Heatmap', fontweight='bold')

# Add correlation values
for i in range(len(correlation_matrix.columns)):
    for j in range(len(correlation_matrix.columns)):
        plt.text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}',
                ha="center", va="center", color="black", fontsize=9)

plt.tight_layout()
plt.savefig('images/08_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("   ✓ Saved: images/08_correlation_heatmap.png\n")
plt.close()

# ============================================================================
# 9. MULTIPLE FORMAT EXPORT
# ============================================================================
print("9. Exporting Chart in Multiple Formats...")

fig, ax = plt.subplots(figsize=(12, 6))
scatter = ax.scatter(df['Previous Scores'], df['Performance Index'], s=80, alpha=0.6,
                     c=df['Hours Studied'], cmap='cool', edgecolors='black', linewidth=0.5)
plt.colorbar(scatter, ax=ax, label='Hours Studied')
ax.set_title('Student Performance vs Previous Scores', fontsize=14, fontweight='bold')
ax.set_xlabel('Previous Scores', fontsize=12)
ax.set_ylabel('Performance Index', fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

formats = ['png', 'jpg', 'pdf']
for fmt in formats:
    filename = f'images/09_previous_vs_performance.{fmt}'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"   ✓ Saved: {filename}")

plt.close()

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "="*80)
print("VISUALIZATION COMPLETE!")
print("="*80)
print("\nGenerated visualizations:")
print("   ✓ 01_line_chart_performance_vs_study.png")
print("   ✓ 02_bar_chart_study_categories.png")
print("   ✓ 03_histogram_performance_distribution.png")
print("   ✓ 04_scatter_sleep_performance.png")
print("   ✓ 05_pie_chart_grade_distribution.png")
print("   ✓ 06_boxplot_study_categories.png")
print("   ✓ 07_dashboard_comprehensive.png")
print("   ✓ 08_correlation_heatmap.png")
print("   ✓ 09_previous_vs_performance.png (PNG, JPG, PDF)")
print("\nAll saved to: images/ folder\n")
