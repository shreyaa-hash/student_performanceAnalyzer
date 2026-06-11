# Student Performance Analysis Report

**Source File:** `student_scores.csv`  
**Generated On:** 2026-06-11 10:47:34  

## 1. Class Overview Summary

| Metric | Value |
| :--- | :--- |
| Total Students | 50 |
| Class Average Score | 75.75% |
| Highest Average Score | 85.8% |
| Lowest Average Score | 61.2% |
| Passing Percentage (Average >= 40%) | 100.0% |
| Best Performing Subject | Computer_Science |
| Toughest Subject (Lowest Average) | History |
| Data Imputation Actions (Missing Scores Filled) | 15 |

### Data Cleaning Log (Imputed Missing Values)
The following missing scores were imputed with the subject's mean score to prevent skewing general performance statistics:

| Student ID | Name | Subject | Filled Value |
| :--- | :--- | :--- | :--- |
| 1019 | Alexander Anderson | Math | 72.1 |
| 1031 | Scarlett Wilson | Science | 76.4 |
| 1036 | Noah Perez | Science | 76.4 |
| 1038 | Jacob Lopez | Science | 76.4 |
| 1048 | Elizabeth Ramirez | Science | 76.4 |
| 1008 | Daniel Williams | English | 79.0 |
| 1020 | Olivia Jones | English | 79.0 |
| 1043 | Lucas Thompson | English | 79.0 |
| 1009 | Ethan Lee | History | 67.5 |
| 1021 | Sophia Lee | History | 67.5 |
| 1046 | Mason Anderson | History | 67.5 |
| 1048 | Elizabeth Ramirez | History | 67.5 |
| 1013 | Abigail Smith | Computer_Science | 83.7 |
| 1027 | Liam Martin | Computer_Science | 83.7 |
| 1044 | Owen Lee | Computer_Science | 83.7 |

## 2. Subject Performance Metrics

| Subject          |   Mean |   Median |   Highest |   Lowest |   Std_Dev |
|:-----------------|-------:|---------:|----------:|---------:|----------:|
| Math             |  72.14 |    70.5  |       100 |       46 |     13.47 |
| Science          |  76.41 |    76.4  |       100 |       52 |     10.47 |
| English          |  79    |    79    |       100 |       57 |      8.77 |
| History          |  67.54 |    68.25 |        95 |       34 |     14.07 |
| Computer_Science |  83.66 |    85    |       100 |       37 |     13.69 |

## 3. Top 5 Performers

|   Student_ID | Name          |   Math |   Science |   English |   History |   Computer_Science |   Total_Score |   Average_Score |
|-------------:|:--------------|-------:|----------:|----------:|----------:|-------------------:|--------------:|----------------:|
|         1033 | Owen Brown    |     84 |        84 |        84 |        77 |                100 |           429 |            85.8 |
|         1005 | Mia Hernandez |     90 |        84 |        83 |        74 |                 90 |           421 |            84.2 |
|         1040 | Mateo Wilson  |     85 |        91 |        97 |        58 |                 88 |           419 |            83.8 |
|         1007 | Mateo Davis   |     80 |        76 |        82 |        76 |                100 |           414 |            82.8 |
|         1012 | Liam Ramirez  |     85 |        85 |        94 |        63 |                 86 |           413 |            82.6 |

## 4. Academic Support Recommendations (Failing Students)

The following students scored below 40% in one or more subjects and require academic intervention:

|   Student_ID | Name              |   Average | Failed_Subjects   |   Count |
|-------------:|:------------------|----------:|:------------------|--------:|
|         1014 | Benjamin Sanchez  |      61.2 | Computer_Science  |       1 |
|         1024 | Elizabeth Ramirez |      67.2 | History           |       1 |
|         1042 | Amelia Davis      |      62.4 | History           |       1 |

## 5. Visualizations Saved
Four visualizations have been generated in the `plots/` directory:
- `plots/subject_comparison.png` - Average subject scores comparison
- `plots/score_distribution.png` - Box plot showing distributions and outliers
- `plots/performance_spread.png` - Class score density and distribution
- `plots/top_performers.png` - Horizontal stacked bars showing top achievers
