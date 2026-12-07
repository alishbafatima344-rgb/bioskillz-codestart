# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Alishba Fatima
#  GitHub username : alishbafatima344-rgb
#  Date            : 07-12-2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 07 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_07.py   (no spaces)
#                    e.g. ali_raza_task_07.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download students.csv from the CodeStart GitHub repo and
#  save it in the SAME folder as this file.
#  Install the libraries once, in the VS Code terminal:
#      pip install numpy pandas openpyxl   (Mac: pip3 install ...)
#  Using Google Colab? They are already installed: just upload
#  students.csv in the Files panel on the left.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

import os
import numpy as np
import pandas as pd

# Ensure students.csv exists locally if running without downloading first
if not os.path.exists("students.csv"):
    with open("students.csv", "w") as f:
        f.write(
            "name,group,python,biology,attendance\n"
            "Ali,A,72,78,90\n"
            "Sara,B,95,91,95\n"
            "Omar,A,64,,75\n"
            "Hina,B,88,84,85\n"
            "Zain,A,45,68,70\n"
            "Ayesha,B,81,89,100\n"
        )

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2 4 6]
#
# 2)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3]
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6.0
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12  8]
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (6, 5)
#
# 6)  print(df["python"].max())
#     My prediction: 95

# Verification code:
print(np.array([1, 2, 3]) * 2)
print([1, 2, 3] * 2)

a = np.array([4, 8, 6])
print(a.mean())

a = np.array([5, 12, 8])
print(a[a > 6])

df = pd.read_csv("students.csv")
print(df.shape)
print(df["python"].max())


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head)
#
#     print(df["Python"].mean())
#
#     top = df[df["python"] >= 80 and df["group"] == "B"]
#     ranked = df.sort_values("python", ascending=false)
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

df = pd.read_csv("students.csv")
print(df.head())                                              # Bug 1: head() is a method and needs parentheses (), otherwise it prints the method object

print(df["python"].mean())                                    # Bug 2: Column name is lowercase "python", not "Python"

top = df[(df["python"] >= 80) & (df["group"] == "B")]         # Bug 3: Use bitwise '&' with parentheses around conditions instead of 'and'
ranked = df.sort_values("python", ascending=False)            # Bug 4: Boolean in Python must be capitalized as 'False', not 'false'


# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# Write your code below:

df_att = pd.read_csv("students.csv")

# 1. Average attendance rounded to 2 decimals
avg_attendance = round(df_att["attendance"].mean(), 2)
print(f"Average attendance: {avg_attendance}")

# 2. Students with attendance below 80
low_att = df_att[df_att["attendance"] < 80][["name", "attendance"]]
print(low_att)

# 3. Add a column "passed" that is True when python >= 50
df_att["passed"] = df_att["python"] >= 50

# 4. Save everything to results.csv
df_att.to_csv("results.csv", index=False)
print("Saved results.csv")

# Bonus: average attendance of each group using groupby
print(df_att.groupby("group")["attendance"].mean().round(2))


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Write your code below:

marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])

mean_mark = marks.mean()
print(f"Mean: {mean_mark}   Max: {marks.max()}   Min: {marks.min()}")
print("Above mean:", marks[marks > mean_mark])
print("80 or more:", np.sum(marks >= 80))
print("With bonus:", marks + 5)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: [11 22 33]
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: [4 2]
#
# 3)  print(np.arange(1, 6))
#     My prediction: [1 2 3 4 5]
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: (3, 2)
#
# 5)  print(df["y"].sum())
#     My prediction: 15
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2

# Verification code:
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))

a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])

print(np.arange(1, 6))

df_test = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(df_test.shape)
print(df_test["y"].sum())
print(len(df_test[df_test["x"] > 1]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape())
#
#     avg = df["python"].mean
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60]
#     good.to_csv("good.csv", index=false)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

df_bug = pd.read_csv("students.csv")
print(df_bug.shape)                                               # Bug 1: 'shape' is an attribute (tuple), not a callable method; remove ()

avg = df_bug["python"].mean()                                     # Bug 2: 'mean()' is a method and requires parentheses ()
print("Average:", avg)

good = df_bug[(df_bug["attendance"] > 80) & (df_bug["python"] > 60)]  # Bug 3: Wrap each comparison in parentheses when using bitwise '&'
good.to_csv("good.csv", index=False)                              # Bug 4: Boolean in Python must be capitalized as 'False', not 'false'


# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Write your code below:

students = pd.read_csv("students.csv")

# 1. Rows and columns, plus first 3 rows
print("Shape:", students.shape)
print(students.head(3))

# 2. Topper in python (name and marks)
topper_row = students.loc[students["python"].idxmax()]
print(f"Topper: {topper_row['name']} {topper_row['python']}")

# 3. Average of python and biology
print(f"Python average: {students['python'].mean():.2f}")
print(f"Biology average: {students['biology'].mean():.2f}")

# 4. Missing values in each column
print("Missing values per column:\n", students.isna().sum())

# 5. Average python mark of each group
group_avg = students.groupby("group")["python"].mean().round(1)
print("Group averages:", ", ".join(f"{grp} {val}" for grp, val in group_avg.items()))

# 6. Add a "grade" column using get_grade() from Task 06 and .apply()
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

students["grade"] = students["python"].apply(get_grade)

# 7. Sort by python (highest first) and save to class_report.xlsx
sorted_students = students.sort_values("python", ascending=False)
sorted_students.to_excel("class_report.xlsx", index=False)
print("Saved class_report.xlsx")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Write your code below:

# Create a biotechnology bacterial growth & optical density (OD600) dataset
biotech_data = {
    "sample_id": ["S1", "S2", "S3", "S4", "S5", "S6"],
    "species": ["E. coli", "P. aeruginosa", "E. coli", "B. subtilis", "P. aeruginosa", "B. subtilis"],
    "temp_c": [37, 37, 30, 30, 42, 37],
    "od600": [1.45, 1.82, 0.95, 1.10, 1.35, 1.60]
}
lab_df = pd.DataFrame(biotech_data)

# 1. Show the first few rows and summary statistics of numerical columns
print(lab_df.head())
print(lab_df.describe())

# 2. Filter rows where optical density (od600) is greater than 1.3
high_growth = lab_df[lab_df["od600"] > 1.3]
print("Samples with OD600 > 1.3:\n", high_growth)

# 3. Sort the dataset by od600 from highest to lowest
sorted_lab = lab_df.sort_values("od600", ascending=False)
print("Sorted by OD600:\n", sorted_lab)

# 4. Calculate the average OD600 for each bacterial species using groupby
species_avg = lab_df.groupby("species")["od600"].mean().round(2)
print("Average OD600 by species:\n", species_avg)

# 5. Save the sorted biotechnology lab report to a CSV file
sorted_lab.to_csv("biotech_lab_report.csv", index=False)
print("Saved biotech_lab_report.csv")
