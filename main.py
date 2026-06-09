#!/usr/bin/env python3
"""
STUDENT PERFORMANCE ANALYTICS - MAIN RUNNER
============================================

Complete Data Analytics Project
Runs all analysis steps in sequence

To run:
    python main.py

This script will:
    1. Load and explore data
    2. Demonstrate NumPy fundamentals
    3. Perform Pandas operations
    4. Execute data cleaning
    5. Create visualizations
    6. Generate complete analysis
    7. Display key findings

Author: Data Analytics Mentor
Created: June 2024
"""

import sys
import subprocess
import os

def print_banner(title):
    """Print a formatted banner"""
    print("\n" + "="*80)
    print(title.center(80))
    print("="*80 + "\n")

def run_script(script_name, description):
    """Run a Python script and handle errors"""
    try:
        print(f"\n{'='*80}")
        print(f"▶ {description}")
        print(f"{'='*80}\n")
        
        subprocess.run([sys.executable, script_name], check=True)
        print(f"\n✓ {description} completed successfully!\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error running {script_name}: {e}")
        return False
    except FileNotFoundError:
        print(f"\n✗ Script not found: {script_name}")
        return False

def main():
    """Main runner function"""
    
    # Check if we're in the right directory
    if not os.path.exists('data/Student_Performance.csv'):
        print("\n✗ Error: Dataset not found!")
        print("  Please make sure you're in the Student_Performance_Analytics folder")
        print("  and that data/Student_Performance.csv exists.\n")
        return False
    
    print_banner("STUDENT PERFORMANCE ANALYTICS PROJECT")
    print("Complete Data Analysis Workflow")
    print("=" * 80)
    print()
    
    scripts = [
        ('01_data_loading.py', 'STEP 1: Data Loading and Exploration'),
        ('02_numpy_fundamentals.py', 'STEP 2: NumPy Fundamentals'),
        ('03_pandas_operations.py', 'STEP 3: Pandas Operations'),
        ('04_data_cleaning.py', 'STEP 4: Data Cleaning and Validation'),
        ('05_visualization.py', 'STEP 5: Data Visualization'),
        ('06_complete_analysis.py', 'STEP 6: Complete Analysis and Insights'),
    ]
    
    completed = 0
    failed = 0
    
    for script, description in scripts:
        if run_script(script, description):
            completed += 1
        else:
            failed += 1
    
    # Print final summary
    print_banner("PROJECT EXECUTION SUMMARY")
    
    print(f"Completed Steps: {completed}/{len(scripts)}")
    print(f"Failed Steps: {failed}/{len(scripts)}\n")
    
    if failed == 0:
        print("✓ ALL STEPS COMPLETED SUCCESSFULLY!\n")
        print("Next Steps:")
        print("  1. Review generated visualizations in 'images/' folder")
        print("  2. Read 'insights_report.md' for detailed findings")
        print("  3. Review 'README.md' for project documentation")
        print("  4. Try modifying the scripts to experiment with the data\n")
        return True
    else:
        print(f"✗ {failed} step(s) failed. Please check the errors above.\n")
        return False

if __name__ == '__main__':
    print("\nStarting Student Performance Analytics Project...")
    print(f"Working directory: {os.getcwd()}\n")
    
    success = main()
    
    print("="*80)
    if success:
        print("Project execution completed successfully!")
        print("All visualizations saved to: images/")
    else:
        print("Project execution encountered errors.")
        print("Please check the error messages above.")
    print("="*80 + "\n")
    
    sys.exit(0 if success else 1)
