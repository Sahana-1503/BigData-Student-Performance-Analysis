
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, avg, count, when, round as spark_round, corr
)
import time

# Start processing timer
start_time = time.perf_counter()

# 1. Create Spark Session
spark = SparkSession.builder \
    .appName("Large Scale Student Performance Analysis") \
    .master("local[*]") \
    .config("spark.sql.shuffle.partitions", "4") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("\n==========================================")
print(" LARGE SCALE STUDENT PERFORMANCE ANALYSIS")
print("==========================================")

# 2. Load large dataset
df = spark.read.csv(
    "dataset/student_data.csv",
    header=True,
    inferSchema=True
)

print("\nDataset loaded successfully!")

# 3. Partition data for parallel processing
df = df.repartition(4).cache()

total_students = df.count()

print("\n===== DATASET INFORMATION =====")
print("Total Student Records:", total_students)
print("Total Columns:", len(df.columns))
print("Number of Spark Partitions:", df.rdd.getNumPartitions())

# 4. Display sample records
print("\n===== STUDENT DATA PREVIEW =====")
df.show(10)

# 5. Overall performance statistics
print("\n===== OVERALL STATISTICS =====")

df.select(
    spark_round(avg("Final_Marks"), 2).alias("Average Marks"),
    spark_round(avg("Attendance"), 2).alias("Average Attendance"),
    spark_round(avg("Study_Hours"), 2).alias("Average Study Hours")
).show()

# 6. Performance classification
df = df.withColumn(
    "Performance",
    when(col("Final_Marks") >= 75, "High Performer")
    .when(col("Final_Marks") >= 50, "Average Performer")
    .otherwise("Low Performer")
)

print("\n===== PERFORMANCE DISTRIBUTION =====")

df.groupBy("Performance").agg(
    count("*").alias("Total Students")
).show()

# 7. Academic risk identification
df = df.withColumn(
    "Risk_Status",
    when(
        (col("Final_Marks") < 50) |
        (col("Attendance") < 60),
        "Needs Support"
    ).otherwise("On Track")
)

print("\n===== ACADEMIC RISK ANALYSIS =====")

df.groupBy("Risk_Status").count().show()

print("\n===== STUDENTS NEEDING SUPPORT =====")

df.filter(
    col("Risk_Status") == "Needs Support"
).select(
    "Student_ID",
    "Attendance",
    "Study_Hours",
    "Final_Marks",
    "Risk_Status"
).show(20)

# 8. Subject-wise performance
print("\n===== SUBJECT-WISE ANALYSIS =====")

df.groupBy("Subject").agg(
    spark_round(avg("Final_Marks"), 2).alias("Average Marks"),
    count("*").alias("Total Students")
).orderBy(
    col("Average Marks").desc()
).show()

# 9. Attendance analysis
print("\n===== ATTENDANCE ANALYSIS =====")

df.groupBy(
    when(
        col("Attendance") >= 75,
        "Good Attendance"
    ).otherwise("Low Attendance").alias("Attendance Category")
).agg(
    spark_round(avg("Final_Marks"), 2).alias("Average Marks"),
    count("*").alias("Students")
).show()

# 10. Correlation analysis
print("\n===== FACTOR CORRELATION ANALYSIS =====")

correlation = df.select(
    corr("Attendance", "Final_Marks").alias("Attendance Correlation"),
    corr("Study_Hours", "Final_Marks").alias("Study Hours Correlation"),
    corr("Assignment_Score", "Final_Marks").alias("Assignment Correlation")
)

correlation.show(truncate=False)

# 11. Show Spark execution plan
print("\n===== SPARK EXECUTION PLAN =====")

df.groupBy("Subject").count().explain()

# 12. Processing time
end_time = time.perf_counter()
processing_time = end_time - start_time

print("\n==========================================")
print("ANALYSIS COMPLETED SUCCESSFULLY")
print("==========================================")
print("Records Processed:", total_students)
print("Spark Partitions:", df.rdd.getNumPartitions())
print("Processing Time:", round(processing_time, 2), "seconds")

spark.stop()
