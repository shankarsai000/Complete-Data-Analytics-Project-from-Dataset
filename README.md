# 📊 Student Performance Analytics — Script-based Data Analytics Project

## 🎓 Project Overview

This repository contains a beginner-to-intermediate data analytics project implemented
as a set of standalone Python scripts. It's designed for:
- Classroom teaching and student workshops
- Self-study and portfolio building
- Interview preparation and practical exercises

Work follows a clear, reproducible workflow: data loading → NumPy demos → Pandas operations
→ data cleaning → visualization → exploratory analysis and insights.

---

## 📈 Dataset Summary

The project uses `data/Student_Performance.csv` containing student performance metrics.

Key facts:
- **Records**: 10,000
- **Features**: 6 (numeric + categorical)
- **Missing values**: 0
- **Duplicate rows found (and removed during cleaning)**: 127

Columns (summary):
- `Hours Studied` — weekly study hours (int)
- `Previous Scores` — historical score (int)
- `Extracurricular Activities` — Yes/No (str)
- `Sleep Hours` — avg daily sleep (int)
- `Sample Question Papers Practiced` — count (int)
- `Performance Index` — target score (float)

Business stakeholders: students, educators, administrators, and parents.

---

## 💻 Technologies & Dependencies

Core libraries (see `requirements.txt`):
```
pandas==2.0.3
numpy==1.24.3
matplotlib==3.7.2
```

Environment:
- Python 3.8+
- Works on Windows / macOS / Linux
- Recommended IDE: Visual Studio Code

---

## 🚀 Quick Start (script-based)

1. Create and activate a Python virtual environment (optional but recommended):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the full pipeline:

```bash
python main.py
```

This executes all steps in order (01 → 06), generates console output, and saves visualizations
to the `images/` folder.

4. Run a single step (example):

```bash
python 05_visualization.py
```

---

## 📁 Project Structure (script-centric)

```
Student_Performance_Analytics/
├── data/
│   └── Student_Performance.csv
├── images/                        # Generated visualizations (PNG/JPG/PDF)
├── 01_data_loading.py
├── 02_numpy_fundamentals.py
├── 03_pandas_operations.py
├── 04_data_cleaning.py
├── 05_visualization.py
├── 06_complete_analysis.py
├── main.py                        # Master runner that executes all steps
├── QUICK_START.py                 # Quick interactive instructions
├── README.md
├── requirements.txt
├── insights_report.md
└── COMPLETION_REPORT.txt
```

---

## 🧭 Workflow Overview (script mapping)

- `01_data_loading.py` — Load CSV, show head/tail, dtypes, describe(), missing/duplicates
- `02_numpy_fundamentals.py` — NumPy demos: arrays, reshaping, stats, NaN handling
- `03_pandas_operations.py` — Selection, filtering, groupby, correlation, binning
- `04_data_cleaning.py` — Duplicate removal, IQR outlier detection, type/range checks
- `05_visualization.py` — 9 publication-ready charts and multi-format export
- `06_complete_analysis.py` — EDA, comparisons, key findings, recommendations
- `main.py` — Runs all scripts sequentially and summarizes results

---

## 📈 Representative Findings (auto-generated)

Summary of model outputs produced by the pipeline:
- **Previous Scores** — very strong correlation with `Performance Index` (r ≈ 0.915)
- **Hours Studied** — moderate positive correlation (r ≈ 0.374)
- **Sleep Hours** & **Practice Papers** — weak correlations in this dataset

Grade distribution (approx., from `06_complete_analysis.py`):
- Poor (<40): 2,562 (≈25.6%)
- Average (40–60): 3,316 (≈33.2%)
- Good (60–75): 2,409 (≈24.1%)
- Excellent (75+): 1,713 (≈17.1%)

These numbers are calculated automatically from the dataset; refer to `06_complete_analysis.py`
and `insights_report.md` for detailed breakdowns and sector-specific recommendations.

---

## 📸 Visualizations

The pipeline generates the following high-quality charts (saved in `images/`):
- `01_line_chart_performance_vs_study.png`
- `02_bar_chart_study_categories.png`
- `03_histogram_performance_distribution.png`
- `04_scatter_sleep_performance.png`
- `05_pie_chart_grade_distribution.png`
- `06_boxplot_study_categories.png`
- `07_dashboard_comprehensive.png`
- `08_correlation_heatmap.png`
- `09_previous_vs_performance.(png|jpg|pdf)`

All charts are saved at 300 DPI and suitable for presentation or portfolio inclusion.

---

## 🛠 Troubleshooting

- `FileNotFoundError: data/Student_Performance.csv` — ensure current directory is the project root
- `ModuleNotFoundError` — install dependencies via `pip install -r requirements.txt`
- If `main.py` exits with an error, run the failing script directly to see the traceback, e.g.:

```bash
python 01_data_loading.py
```

If you need help interpreting errors, open an issue or ask for support with the error traceback.

---

## 🔭 Next Steps & Enhancements

- Add predictive modeling (scikit-learn)
- Create interactive dashboards (Plotly/Dash)
- Expand dataset and add temporal analysis
- Add unit tests for scripts

---

## 🤝 Contributing

Fork the repo, create a branch, and submit a pull request. For teaching adaptations,
please include exercise prompts and expected outputs for students.

---

Thank you for using this project — it's ready for classroom use, workshops, and portfolio showcase.


## 📚 Resources & References

### Python Documentation
- [Pandas Official Docs](https://pandas.pydata.org/)
- [NumPy User Guide](https://numpy.org/doc/stable/)
- [Matplotlib Tutorial](https://matplotlib.org/stable/tutorials/)

### Learning Materials
- Real Python: Data Analysis Tutorials
- Kaggle: Dataset and Tutorials
- DataCamp: Interactive Courses

### Tools
- Jupyter Notebook: Interactive environment
- VS Code: Code editor with extensions
- Google Colab: Free cloud environment

---

## ⚠️ Troubleshooting

### Common Issues

**Issue**: ModuleNotFoundError when importing pandas
```bash
# Solution: Install missing package
pip install pandas
```

**Issue**: CSV file not found
```python
# Solution: Check file path
import os
print(os.getcwd())  # Verify current directory
```

**Issue**: Plots not displaying
```python
# Solution: Add magic command in Jupyter
%matplotlib inline
```

**Issue**: Memory error with large datasets
```python
# Solution: Read data in chunks
chunks = pd.read_csv('file.csv', chunksize=10000)
```

---

## 📄 License & Attribution

- **Dataset**: Educational institution performance data
- **Project**: Open source - MIT License
- **Usage**: Free for educational and commercial purposes
- **Attribution**: Appreciated but not required

---

## 👨‍💼 About This Project

### Created For
- **BCA/B.Tech Students**: Complete data analytics introduction
- **Career Changers**: Practical data science foundation
- **Job Seekers**: Portfolio-worthy project
- **Educators**: Teaching material template

### Teaching Philosophy
- **Concept First**: Explain before coding
- **Output Focused**: Interpret results immediately
- **Real-World Context**: Business applications
- **Progressive Learning**: Beginner to intermediate

### Project Timeline
- **Time to Complete**: 3-5 hours (self-paced)
- **Difficulty**: Intermediate
- **Prerequisites**: Basic Python knowledge

---

## ✉️ Contact & Support

- **Questions?** Review the notebook comments
- **Issues?** Check troubleshooting section
- **Suggestions?** Submit feedback
- **Improvements?** Create pull requests

---

## 🎓 Certificate of Completion

Upon completing this project, you should be able to:
✅ Load and explore datasets with Pandas
✅ Perform data cleaning and validation
✅ Create publication-ready visualizations
✅ Perform exploratory data analysis
✅ Generate insights and recommendations
✅ Create professional reports

**Congratulations on taking this step in your data analytics journey!** 🎉

---

**Last Updated**: June 2024  
**Project Status**: Active & Maintained  
**Version**: 1.0
