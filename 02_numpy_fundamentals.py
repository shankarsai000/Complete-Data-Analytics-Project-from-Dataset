"""
STUDENT PERFORMANCE ANALYTICS
Step 2: NumPy Fundamentals
=========================
Learn how to:
- Create NumPy arrays
- Perform mathematical operations
- Calculate statistics
- Handle array manipulations
"""

import numpy as np
import pandas as pd

print("\n" + "="*80)
print("STEP 2: NUMPY FUNDAMENTALS")
print("="*80 + "\n")

# Load data for reference
df = pd.read_csv('data/Student_Performance.csv')

# ============================================================================
# 1. CREATING NUMPY ARRAYS
# ============================================================================
print("1. CREATING NUMPY ARRAYS\n")

# 1D Array
scores = np.array([85, 90, 75, 88, 92])
print(f"1D Array (Scores): {scores}")
print(f"   Shape: {scores.shape}")
print(f"   Data type: {scores.dtype}\n")

# 2D Array
performance_matrix = np.array([
    [85, 90, 78],  # Student 1
    [92, 88, 95],  # Student 2
    [70, 75, 68]   # Student 3
])
print(f"2D Array (3×3 Matrix):\n{performance_matrix}")
print(f"   Shape: {performance_matrix.shape}\n")

# Special arrays
zeros = np.zeros((3, 3))
ones = np.ones(5)
range_arr = np.arange(0, 10, 2)

print(f"Array of zeros (3×3):\n{zeros}\n")
print(f"Array of ones: {ones}\n")
print(f"Range array (0-10, step 2): {range_arr}\n")

# ============================================================================
# 2. MATHEMATICAL OPERATIONS
# ============================================================================
print("\n2. MATHEMATICAL OPERATIONS\n")

scores = np.array([85, 90, 75, 88, 92])
print(f"Original scores: {scores}")
print(f"Add 5: {scores + 5}")
print(f"Multiply by 1.1: {scores * 1.1}")
print(f"Divide by 10: {scores / 10}\n")

# Element-wise operations
study_hours = np.array([7, 8, 5, 7, 9])
print(f"Study hours: {study_hours}")
print(f"Performance per study hour: {scores / study_hours}\n")

# ============================================================================
# 3. STATISTICAL OPERATIONS
# ============================================================================
print("\n3. STATISTICAL OPERATIONS\n")

print(f"Mean: {np.mean(scores):.2f}")
print(f"Median: {np.median(scores):.2f}")
print(f"Std Dev: {np.std(scores):.2f}")
print(f"Min: {np.min(scores)}")
print(f"Max: {np.max(scores)}")
print(f"Sum: {np.sum(scores)}\n")

# Using actual data
perf_data = df['Performance Index'].values
print(f"Dataset Statistics:")
print(f"   Mean Performance: {np.mean(perf_data):.2f}")
print(f"   Median Performance: {np.median(perf_data):.2f}")
print(f"   Std Dev: {np.std(perf_data):.2f}")
print(f"   Range: {np.min(perf_data):.0f} to {np.max(perf_data):.0f}\n")

# ============================================================================
# 4. RESHAPING AND INDEXING
# ============================================================================
print("\n4. RESHAPING AND INDEXING\n")

arr_1d = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
print(f"Original 1D array: {arr_1d}")

arr_2d = arr_1d.reshape(3, 4)
print(f"Reshaped to 3×4:\n{arr_2d}\n")

# Indexing
print(f"arr_2d[0, 0] = {arr_2d[0, 0]}")
print(f"arr_2d[1, 2] = {arr_2d[1, 2]}")
print(f"First row: {arr_2d[0, :]}")
print(f"Last column: {arr_2d[:, -1]}\n")

# ============================================================================
# 5. SLICING
# ============================================================================
print("\n5. SLICING\n")

data = np.array([10, 20, 30, 40, 50, 60, 70, 80])
print(f"Original array: {data}")
print(f"data[0:3]: {data[0:3]}")
print(f"data[-2:]: {data[-2:]}")
print(f"data[::2]: {data[::2]}")
print(f"data[::-1]: {data[::-1]}\n")

# ============================================================================
# 6. HANDLING NaN AND INFINITE VALUES
# ============================================================================
print("\n6. HANDLING NaN AND INFINITE VALUES\n")

data_with_nan = np.array([85, np.nan, 75, 88, np.nan, 92])
print(f"Array with NaN: {data_with_nan}")
print(f"Mean (with NaN): {np.mean(data_with_nan)}")
print(f"Mean (ignoring NaN): {np.nanmean(data_with_nan):.2f}")
print(f"Count non-NaN: {np.count_nonzero(~np.isnan(data_with_nan))}\n")

# Infinity handling
data_inf = np.array([1, 2, np.inf, 4, -np.inf, 6])
print(f"Array with infinity: {data_inf}")
print(f"Replace infinity: {np.where(np.isinf(data_inf), 0, data_inf)}\n")

print("="*80)
print("NUMPY FUNDAMENTALS COMPLETE!")
print("="*80 + "\n")
