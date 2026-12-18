
import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="🎓",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("dataset/student_data.csv")

    df["Performance"] = df["Final_Marks"].apply(
        lambda x: "High Performer" if x >= 75
        else "Average Performer" if x >= 50
        else "Low Performer"
    )

    df["Risk_Status"] = df.apply(
        lambda row: "Needs Support"
        if row["Final_Marks"] < 50 or row["Attendance"] < 60
        else "On Track",
        axis=1
    )

    return df


df = load_data()

# Big Data project information
dataset_size = os.path.getsize("dataset/student_data.csv") / (1024 * 1024)
total_records = len(df)
total_columns = len(df.columns) - 2

# Title
st.title("🎓 Student Performance Analysis")
st.caption("Big Data Analytics using Apache PySpark")
st.markdown("---")

# Big Data Overview
st.subheader("🚀 Big Data Processing Overview")

b1, b2, b3, b4 = st.columns(4)

b1.metric("Dataset Records", f"{total_records:,}")
b2.metric("Dataset Size", f"{dataset_size:.2f} MB")
b3.metric("Spark Partitions", "4")
b4.metric("Processing Time", "47.09 sec")

st.caption(
    "Dataset processed using Apache Spark in local parallel mode "
    "with 4 partitions. Processing time is from the latest "
    "successful PySpark analysis run."
)

st.markdown("---")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

subjects = st.sidebar.multiselect(
    "Select Subjects",
    options=sorted(df["Subject"].unique()),
    default=sorted(df["Subject"].unique())
)

performance = st.sidebar.multiselect(
    "Select Performance",
    options=["High Performer", "Average Performer", "Low Performer"],
    default=["High Performer", "Average Performer", "Low Performer"]
)

filtered_df = df[
    (df["Subject"].isin(subjects)) &
    (df["Performance"].isin(performance))
]

# KPI calculations
total = len(filtered_df)

average_marks = filtered_df["Final_Marks"].mean() if total else 0
average_attendance = filtered_df["Attendance"].mean() if total else 0

at_risk = len(
    filtered_df[filtered_df["Risk_Status"] == "Needs Support"]
)

# KPI cards
st.subheader("📊 Overall Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", f"{total:,}")
c2.metric("Average Marks", f"{average_marks:.2f}")
c3.metric("Average Attendance", f"{average_attendance:.2f}%")
c4.metric("Students Needing Support", f"{at_risk:,}")

st.markdown("---")

# Performance distribution
st.subheader("1. Performance Distribution")

performance_counts = (
    filtered_df["Performance"]
    .value_counts()
    .reindex(
        ["High Performer", "Average Performer", "Low Performer"],
        fill_value=0
    )
)

left, right = st.columns(2)

with left:
    st.bar_chart(performance_counts)

with right:
    st.write("Performance Summary")
    st.dataframe(
        performance_counts.rename("Students"),
        use_container_width=True
    )

st.markdown("---")

# Subject analysis
st.subheader("2. Subject-wise Performance")

subject_analysis = filtered_df.groupby("Subject").agg(
    Average_Marks=("Final_Marks", "mean"),
    Student_Count=("Student_ID", "count")
).round(2)

left, right = st.columns(2)

with left:
    st.bar_chart(subject_analysis["Average_Marks"])

with right:
    st.dataframe(subject_analysis, use_container_width=True)

st.markdown("---")

# Attendance analysis
st.subheader("3. Attendance vs Final Marks")

if total:
    st.scatter_chart(
        filtered_df,
        x="Attendance",
        y="Final_Marks",
        color="Performance"
    )
else:
    st.info("No students match the selected filters.")

st.markdown("---")

# Correlation analysis
st.subheader("4. Factors Affecting Student Performance")

correlation_data = filtered_df[
    ["Attendance", "Study_Hours", "Assignment_Score", "Final_Marks"]
].corr().round(2)

st.write("Correlation between student activities and final marks")

st.dataframe(
    correlation_data,
    use_container_width=True
)

st.bar_chart(
    correlation_data["Final_Marks"].drop("Final_Marks")
)

st.info(
    "Correlation indicates the strength of a relationship. "
    "It does not prove that one factor causes another."
)

st.markdown("---")

# Academic risk analysis
st.subheader("5. Academic Risk Identification")

risk_df = filtered_df[
    filtered_df["Risk_Status"] == "Needs Support"
]

st.write(f"Students requiring academic support: {len(risk_df):,}")

st.dataframe(
    risk_df[
        ["Student_ID", "Subject", "Attendance",
         "Study_Hours", "Final_Marks", "Risk_Status"]
    ],
    use_container_width=True
)

# Individual student insights
st.markdown("---")
st.subheader("6. Individual Student Academic Insights")

if total > 0:

    student_ids = sorted(filtered_df["Student_ID"].unique())

    selected_id = st.selectbox(
        "Select Student ID",
        student_ids
    )

    student = filtered_df[
        filtered_df["Student_ID"] == selected_id
    ].iloc[0]

    st.write(f"### Academic Report: Student {selected_id}")

    col1, col2, col3 = st.columns(3)

    col1.metric("Final Marks", f"{student['Final_Marks']:.2f}")
    col2.metric("Attendance", f"{student['Attendance']}%")
    col3.metric("Study Hours", f"{student['Study_Hours']} hrs/day")

    issues = []
    recommendations = []

    if student["Final_Marks"] < 50:
        issues.append("Low academic marks")
        recommendations.append(
            "Practice more questions and revise important concepts."
        )

    if student["Attendance"] < 60:
        issues.append("Low attendance")
        recommendations.append(
            "Improve classroom attendance and attend regular lectures."
        )

    if student["Study_Hours"] < 2:
        issues.append("Insufficient study hours")
        recommendations.append(
            "Increase daily study time to at least 2-3 hours."
        )

    if student["Assignment_Score"] < 50:
        issues.append("Low assignment performance")
        recommendations.append(
            "Complete assignments regularly and clarify doubts."
        )

    if issues:
        st.warning("Academic Improvement Required")

        st.write("**Identified Areas:**")
        for issue in issues:
            st.write("•", issue)

        st.write("**Recommended Actions:**")
        for recommendation in recommendations:
            st.write("•", recommendation)

    else:
        st.success(
            "Good academic progress! Continue maintaining "
            "your current performance."
        )

else:
    st.info("No students available for the selected filters.")

# Download option
st.markdown("---")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Student Analysis CSV",
    data=csv,
    file_name="student_performance_analysis.csv",
    mime="text/csv"
)

st.caption(
    "Student Performance Analysis | Big Data Mini Project | "
    "Powered by Apache PySpark, Pandas and Streamlit"
)
