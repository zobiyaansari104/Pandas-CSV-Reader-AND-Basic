"""
=========================================================
PROJECT 2 : Pandas CSV Reader & Basic Analysis
=========================================================
Topics Covered:
- Reading CSV file
- Displaying rows and columns
- Checking data types
- Summary statistics
- Filtering data
- Selecting columns
- Saving filtered data
=========================================================
"""

import pandas as pd

print("=" * 60)
print("      PANDAS CSV READER & BASIC ANALYSIS")
print("=" * 60)

# Read CSV file
df = pd.read_csv("students.csv")

# Display complete dataset
print("\n===== COMPLETE DATASET =====")
print(df)

# Display first 5 rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())

# Display last 5 rows
print("\n===== LAST 5 ROWS =====")
print(df.tail())

# Display column names
print("\n===== COLUMN NAMES =====")
print(df.columns)

# Display data types
print("\n===== DATA TYPES =====")
print(df.dtypes)

# Display dataset shape
print("\n===== SHAPE OF DATASET =====")
print(df.shape)

# Summary statistics
print("\n===== SUMMARY STATISTICS =====")
print(df.describe())

# Mean marks
print("\n===== AVERAGE MARKS =====")
print(df["Marks"].mean())

# Maximum marks
print("\n===== HIGHEST MARKS =====")
print(df["Marks"].max())

# Minimum marks
print("\n===== LOWEST MARKS =====")
print(df["Marks"].min())

# Filter students with marks greater than 70
high_marks = df[df["Marks"] > 70]

print("\n===== STUDENTS WITH MARKS > 70 =====")
print(high_marks)

# Select specific columns
print("\n===== NAME AND MARKS COLUMNS =====")
print(df[["Name", "Marks"]])

# Save filtered data
high_marks.to_csv("high_marks_students.csv", index=False)

print("\nFiltered data saved successfully!")

print("\n" + "=" * 60)
print("              PROJECT COMPLETED")
print("=" * 60)
