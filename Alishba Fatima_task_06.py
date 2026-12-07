# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Alishba Fatima
#  GitHub username : alishbafatima344-rgb
#  Date            : 07-12-2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 06 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_06.py   (no spaces)
#                    e.g. ali_raza_task_06.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download marks.csv from the CodeStart GitHub repo and save
#  it in the SAME folder as this file (needed for Task 4).
#  Install the libraries once, in the VS Code terminal:
#      pip install pandas openpyxl     (Mac: pip3 install ...)
# ============================================================

import math
import csv
import os

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction: 8
#
# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction:
#     Hi
#     None
#
# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction: 15
#
# 4)  print(round(7.456, 1))
#     My prediction: 7.5
#
# 5)  import math
#     print(math.sqrt(49))
#     My prediction: 7.0
#
# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction:
#     0 a
#     1 b

# Verification code:
def f(x):
    return x * 2
print(f(4))

def g():
    print("Hi")
r = g()
print(r)

def h(a, b=10):
    return a + b
print(h(5))

print(round(7.456, 1))

print(math.sqrt(49))

for i, c in enumerate("ab"):
    print(i, c)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
def average(nums):               # Bug 1: Missing colon ':' at the end of the function definition
    total = sum(nums)
    avg = total / len(nums)
    return avg                   # Bug 2: Missing 'return avg' statement (causes function to return None)

result = average([72, 95])       # Bug 3: Function expects a single list/sequence, not 2 separate arguments
print(f"Average: {result}")

import math                      # Bug 4: Module name is 'math', not 'maths'
print(math.sqrt(16))


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
def calc_bmi(weight, height):
    return weight / (height ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi = calc_bmi(weight, height)
category = bmi_category(bmi)
print(f"BMI: {bmi:.2f} ({category})")


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * (r ** 2)

def is_even(n):
    """Return True if n is an even integer, otherwise False."""
    return n % 2 == 0

def c_to_f(c):
    """Convert temperature from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

print(f"circle_area(3) -> {circle_area(3):.2f}")
print(f"is_even(7)     -> {is_even(7)}")
print(f"c_to_f(37)     -> {c_to_f(37)}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1) My prediction: Salam, Sara!
# 2) My prediction:
#    5
#    None
# 3) My prediction: (1, 9)
# 4) My prediction: (3, 2)
# 5) My prediction: ['fig', 'kiwi', 'mango']
# 6) My prediction: 5

# Verification code:
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Sara", "Salam"))

def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)

def min_max(nums):
    return min(nums), max(nums)
print(min_max([4, 9, 1]))

print(divmod(17, 5))

print(sorted(["kiwi", "fig", "mango"], key=len))

from math import ceil
print(ceil(4.1))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                   # Bug 1: 'return total' must be indented inside the function

result = get_total([10, 20, 30])
print(result)                      # Bug 2: 'total' is a local variable; print 'result' instead

with open("total.txt", "w") as f:  # Bug 3: File must be opened in write mode ("w"), not read mode ("r")
    f.write(str(result))           # Bug 4: .write() requires a string; convert integer 'result' using str()


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
if not os.path.exists("marks.csv"):
    with open("marks.csv", "w") as f:
        f.write("name,marks\nAli,72\nSara,95\nOmar,64\nHina,88\n")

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

report_lines = []
all_marks = []

with open("marks.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        marks = int(row["marks"])
        grade = get_grade(marks)
        line = f"{name}: {marks} - {grade}"
        print(line)
        report_lines.append(line)
        all_marks.append(marks)

with open("report.txt", "w") as out_file:
    for line in report_lines:
        out_file.write(line + "\n")

if all_marks:
    avg = sum(all_marks) / len(all_marks)
    print(f"Class average: {avg:.2f}")

# Bonus: check average with pandas
try:
    import pandas as pd
    df = pd.read_csv("marks.csv")
    print(f"Pandas check average: {df['marks'].mean():.2f}")
except ImportError:
    pass


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option A: GC Content Calculator
def gc_content(seq):
    """Calculate and return the GC percentage of a DNA sequence."""
    seq = seq.upper().strip()
    if not seq:
        return 0.0
    gc_count = seq.count("G") + seq.count("C")
    return round((gc_count / len(seq)) * 100, 2)

print(f"GC content ('ATGCGC'): {gc_content('ATGCGC')}%")
print(f"GC content ('ATGCGCTAGC'): {gc_content('ATGCGCTAGC')}%")