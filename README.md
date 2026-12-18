# Big Data Analytics for Student Performance and Risk Identification

An academic Big Data analytics project that processes student performance records, analyzes academic patterns, and identifies students who may need additional academic support using Hadoop, Hive, PySpark, Python, and Streamlit.

## Project Overview

Educational institutions generate large amounts of academic data, including attendance, study hours, assignment scores, internal marks, and final marks. Analyzing these records manually can be time-consuming.

This project demonstrates how Big Data technologies can be used to store, process, analyze, and visualize student academic records. It also applies rule-based classification to identify records that may require academic attention.

## Objectives

- Analyze large volumes of student academic records.
- Store datasets using Hadoop Distributed File System (HDFS).
- Perform SQL-based analysis using Apache Hive.
- Process and aggregate data using PySpark.
- Visualize academic performance through an interactive dashboard.
- Identify students who may need academic support using predefined rules.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data generation and analysis |
| Apache Hadoop (HDFS) | Dataset storage |
| Apache Hive | SQL-based data querying |
| Apache Spark (PySpark) | Data processing and aggregation |
| Pandas | Dashboard data handling |
| Streamlit | Interactive dashboard |
| Matplotlib / Plotly | Data visualization |
| Git and GitHub | Version control |

## Dataset Description

The project uses a synthetically generated dataset containing **100,000 student-subject records**.

The dataset includes:

- Student_ID
- Attendance
- Study_Hours
- Assignment_Score
- Internal_Marks
- Subject
- Final_Marks

The dataset covers five subjects:

- Big Data
- DBMS
- Java
- Python
- Computer Networks

*Note: The dataset is synthetically generated for academic demonstration and does not contain actual institutional student records.*

## System Architecture

1. **Data Generation:** Python generates the synthetic student dataset.
2. **Data Storage:** The CSV dataset is uploaded to Hadoop HDFS.
3. **Data Querying:** Apache Hive performs SQL-based queries and aggregations on the HDFS dataset.
4. **Data Processing:** PySpark processes records, partitions the dataset, and calculates performance statistics.
5. **Visualization:** Streamlit presents the analysis through an interactive dashboard using Pandas.

## Key Features

- Student performance distribution.
- Subject-wise average marks analysis.
- Attendance and academic performance analysis.
- Identification of low-performing records.
- Academic risk classification.
- Individual student insights.
- Downloadable analysis results.

## Risk Identification Logic

The project uses predefined rules to classify academic records.

**Performance Classification**

| Category | Condition |
|---|---|
| High Performer | Final Marks >= 75 |
| Average Performer | Final Marks >= 50 and < 75 |
| Low Performer | Final Marks < 50 |

**Academic Support Classification**

```python
if Final_Marks < 50 or Attendance < 60:
    risk = "Needs Support"
else:
    risk = "On Track"
```

This is a rule-based classification approach and does not use a trained machine learning model.

## Implementation Results

| Metric | Result |
|---|---:|
| Total records processed | 100,000 |
| Average final marks | 57.99 |
| Average attendance | 70.04% |
| Needs Support | 48,299 |
| On Track | 51,701 |
| PySpark partitions | 4 |

The results are calculated from the synthetic dataset. Risk counts refer to student-subject records, not necessarily unique students.

## Project Structure

```text
BigData/
│
├── app.py
├── generate_data.py
├── .gitignore
│
├── dataset/
│   └── student_data.csv
│
└── src/
    └── analysis.py
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/BigData-Student-Performance-Analysis.git
cd BigData-Student-Performance-Analysis
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install streamlit pandas matplotlib plotly pyspark
```

### 5. Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

### 6. Run the PySpark analysis

Run the analysis script from the project root:

```bash
python src/analysis.py
```

### 7. Hadoop and Hive setup

Hadoop and Hive require separate installation and configuration.

After configuring Hadoop and Hive:

```bash
start-dfs.sh
```

Upload the dataset to HDFS:

```bash
hdfs dfs -mkdir -p /student_analysis
hdfs dfs -put -f student_data.csv /student_analysis/
```

Connect to Hive using Beeline:

```bash
beeline -u jdbc:hive2://localhost:10000/default
```

The Hive external table can then be used to query the dataset stored in HDFS.

*The Hadoop and Hive components in this implementation run in a single-node local environment. The Streamlit dashboard reads the CSV independently using Pandas.*

## Future Enhancements

- Integrate institutional student datasets with appropriate authorization.
- Introduce machine learning models for academic risk prediction.
- Generate personalized academic improvement recommendations.
- Add automated alerts for students requiring attention.
- Deploy the dashboard to a cloud platform.

## Conclusion

This project demonstrates the application of Big Data technologies to student academic performance analysis. By combining HDFS storage, Hive queries, PySpark processing, and interactive visualization, the system provides useful insights into academic patterns and helps identify records that may require additional academic support.

## Author

**Sahana B U**

B.E. Computer Science and Engineering  
Vidyavardhaka College of Engineering, Mysuru

