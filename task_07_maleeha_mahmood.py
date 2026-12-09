# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Maleeha Mahmood
#  GitHub username : maleehamahmood
#  Date            : 09-12-26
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

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2,4,6]
print(np.array([1, 2, 3]) * 2)

# 2)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3]
print([1, 2, 3] * 2)

# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6.0
a = np.array([4, 8, 6])
print(a.mean())

# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12 8]
a = np.array([5, 12, 8])
print(a[a > 6])

# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (6, 5)
df = pd.read_csv("students.csv")
print(df.shape)

# 6)  print(df["python"].max())
#     My prediction: 95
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
print(df.head())  #Missing bracket
print(df["python"].mean())  # python instead of capital P
top = df[(df["python"] >= 80) & (df["group"] == "B")]  # Use & instead of and
ranked = df.sort_values("python", ascending=False)  # False f capital
print(top)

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
df = pd.read_csv("students.csv")
avg_attendance = round(df["attendance"].mean(), 2)
print("Average attendance:", avg_attendance)
below_80 = df[df["attendance"] < 80]
print(below_80[["name", "attendance"]])
df["passed"] = df["python"] >= 50
df.to_csv("results.csv", index=False)
group_avg = df.groupby("group")["attendance"].mean()
print("Average attendance by group:")
print(group_avg)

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
mean_marks = marks.mean()
max_marks = marks.max()
min_marks = marks.min()
print(f"Mean: {mean_marks}   Max: {max_marks}   Min: {min_marks}")
above_mean = marks[marks > mean_marks]
print("Above mean:", above_mean)
count_80_or_more = np.sum(marks >= 80)
print("80 or more:", count_80_or_more)
marks_with_bonus = marks + 5
print("With bonus:", marks_with_bonus)

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: [11, 22, 33]
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))

# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: [4 2]
a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])

# 3)  print(np.arange(1, 6))
#     My prediction: [1 2 3 4 5]
print(np.arange(1, 6))

# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: (3, 2)
df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(df.shape)

# 5)  print(df["y"].sum())
#     My prediction: 15
print(df["y"].sum())

# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2
print(len(df[df["x"] > 1]))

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
df = pd.read_csv("students.csv")
print(df.shape)  # Remove bracket
avg = df["python"].mean()  # Added bracket for mean
print("Average:", avg)
good = df[(df["attendance"] > 80) & (df["python"] > 60)]  # Added bracket
good.to_csv("good.csv", index=False)  # false f capital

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
df = pd.read_csv("students.csv")
print(df.shape) #how many rows and columns
print(df.head(3)) #first 3 rows
topper = df.loc[df["python"].idxmax()] #topper
print("Topper:", topper["name"], topper["python"]) #topper name and marks
avg_python = df["python"].mean()
avg_biology = df["biology"].mean()
print("Average Python:", avg_python)
print("Average Biology:", avg_biology)
missing_values = df.isnull().sum() #missing values in each column
print("Missing values:\n", missing_values)
group_avg_python = df.groupby("group")["python"].mean() #avg marks of each group
print("Group averages:\n", group_avg_python)
def get_grade(mark): #get grade function
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    elif mark >= 70:
        return 'C'
    elif mark >= 60:
        return 'D'
    else:
        return 'F'
df["grade"] = df["python"].apply(get_grade)
df_sorted = df.sort_values("python", ascending=False) #sort
df_sorted.to_excel("class_report.xlsx", index=False)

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
df = pd.read_csv("patients.csv")
print(df.head()) # first 5 rows
print(df.describe()) # summary 
filtered_df = df[df["age"] > 50] #filter rows with age > 50
print(filtered_df)
sorted_df = df.sort_values("weight") #sort by weight
print(sorted_df)
df.to_csv("patients_report.csv", index=False) #save to csv