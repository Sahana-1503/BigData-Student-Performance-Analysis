
import pandas as pd
import numpy as np
import os

# Generate a large synthetic student dataset
np.random.seed(42)

total_students = 100000

print("Generating student records...")

data = {
    "Student_ID": range(100001, 100001 + total_students),

    "Attendance": np.random.randint(40, 101, total_students),

    "Study_Hours": np.random.randint(1, 9, total_students),

    "Assignment_Score": np.random.randint(30, 101, total_students),

    "Internal_Marks": np.random.randint(20, 101, total_students),

    "Subject": np.random.choice(
        ["Big Data", "DBMS", "Java", "Python",
         "Computer Networks"],
        total_students
    )
}

df = pd.DataFrame(data)

# Calculate final marks
df["Final_Marks"] = (
    df["Attendance"] * 0.15
    + df["Study_Hours"] * 3
    + df["Assignment_Score"] * 0.20
    + df["Internal_Marks"] * 0.35
    + np.random.normal(0, 5, total_students)
).clip(0, 100).round(2)

# Create dataset directory
os.makedirs("dataset", exist_ok=True)

# Save CSV
file_path = "dataset/student_data.csv"

df.to_csv(file_path, index=False)

# Display dataset information
file_size = os.path.getsize(file_path) / (1024 * 1024)

print("\n================================")
print("LARGE DATASET CREATED SUCCESSFULLY")
print("================================")

print("Total Student Records:", len(df))
print("Number of Columns:", len(df.columns))
print("Dataset Size:", round(file_size, 2), "MB")

print("\nDataset Preview:")
print(df.head())

print("\nDataset Statistics:")
print(df.describe())

print("\nDataset saved at:", file_path)
