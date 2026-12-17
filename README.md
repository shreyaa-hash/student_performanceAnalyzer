# Student Performance Analyzer

<p align="center"><strong>🧪 Local Project — no public demo currently configured</strong> &nbsp;•&nbsp; <a href="https://github.com/shreyaa-hash/student_performanceAnalyzer"><strong>💻 Source Code</strong></a></p>

An interactive data-analysis project that processes student marks, cleans missing values, calculates subject-wise statistics, and presents insights through both a command-line interface and a Streamlit dashboard.

## Features
- Interactive Streamlit dashboard and CLI menu.
- Data cleaning and missing-score imputation using subject means.
- Mean, median, highest, lowest, and standard-deviation calculations.
- Identification of students who may need academic support.
- Visualizations including bar charts, box plots, and histograms.
- Export of cleaned data and performance reports.

## Tech Stack
- Python
- Pandas and NumPy
- Matplotlib
- Streamlit
- CSV

## Run Locally
```bash
git clone https://github.com/shreyaa-hash/student_performanceAnalyzer.git
cd student_performanceAnalyzer
python -m venv .venv
```

Activate the virtual environment, then install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

For the command-line version:
```bash
python main.py
```

## Repository Files
- `app.py` — Streamlit dashboard.
- `main.py` — CLI entry point.
- `analyzer.py` — analysis and visualization logic.
- `data_generator.py` — sample data generation.
- `student_scores.csv` — sample dataset.
- `requirements.txt` — Python dependencies.

## Live Demo
No hosted Streamlit deployment is configured. Run the dashboard locally using the command above.

---
Developed by **Shreya Gupta** · [GitHub](https://github.com/shreyaa-hash)
