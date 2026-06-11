# 📊 Student Performance Analyzer

An interactive data analytics platform built with **Python, NumPy, Pandas, and Matplotlib** that processes student academic performance records, calculates key statistics, cleans missing fields, and serves both an interactive terminal **CLI Dashboard** and a rich **Streamlit Web Dashboard**.

---

## 🚀 Key Features

* **Interactive Streamlit Web Dashboard**: Explore statistics in real-time, modify threshold parameters with sliders, view dynamic charts, query data, and download clean datasets.
* **Interactive CLI Terminal Menu**: Run analysis, view custom styled tables, export files, and configure dataset generation through the console.
* **Smart Data Cleaning**: Ingests raw CSV data and auto-imputes missing score fields (`NaN`) using corresponding subject class means.
* **Subject Statistics**: Computes Mean, Median, Highest, Lowest, and Standard Deviation for all subjects.
* **Support Recommendations**: Identifies struggling students who fall below target grades or fail individual subjects.
* **Statistical Visualizations**: Generates four matplotlib plots (bar charts, box plots, histograms, and stacked charts).

---

## 🛠️ Tech Stack & Objectives

* **Core**: Python, NumPy, Pandas, Matplotlib, Streamlit
* **Objectives**:
  * Practice data preprocessing and analysis techniques.
  * Perform statistical computations on real-world datasets.
  * Create meaningful data visualizations for better decision-making.
  * Build a foundation for future AI and Machine Learning projects.

---

## 📂 Repository Structure

* `app.py`: Streamlit web application dashboard.
* `main.py`: Command-line interface main loop.
* `analyzer.py`: Main backend library containing statistical calculations, data-cleaning, and plotting methods.
* `data_generator.py`: Generates mock student dataset containing randomized scores and missing values.
* `requirements.txt`: Project package dependencies.
* `student_scores.csv`: Generated mock student dataset.
* `performance_report.md`: Standard markdown report exported by the analyzer.
* `plots/`: Export directory for generated static plots.

---

## 📦 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/shreyaa-hash/student_performanceAnalyzer.git
   cd student_performanceAnalyzer
   ```

2. **Install Dependencies**
   Ensure you have Python 3.8+ installed. Run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate Sample Data (Optional)**
   The project contains a pre-populated dataset, but you can generate a new mock dataset with custom student counts:
   ```bash
   python data_generator.py
   ```

---

## 🖥️ How to Run

### 1. Launch the Web Dashboard (Streamlit)
To open the interactive web application in your default browser, run:
```bash
streamlit run app.py
```

### 2. Launch the CLI Dashboard (Console)
To interact with the analyzer directly in your terminal, run:
```bash
python main.py
```

---

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience with:

* Data cleaning and manipulation using Pandas.
* Numerical computations using NumPy.
* Data visualization using Matplotlib.
* File handling and structured data analysis in Python.
* Converting raw data into actionable insights.

---

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.
