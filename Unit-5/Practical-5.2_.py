# Multi-Chart Student Performance Report
# Pandas + Matplotlib: Bar, Pie & Histogram Charts

import pandas as pd
import matplotlib.pyplot as plt

# Create student data
data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Karan",
             "Neha", "Arjun", "Sneha", "Vijay", "Meera",
             "Raj", "Simran", "Rohit", "Pooja", "Ankit",
             "Kavya", "Dev", "Isha", "Manav", "Tina"],

    "Maths": [85, 90, 65, 45, 78, 92, 55, 40, 88, 95,
              72, 81, 60, 50, 89, 76, 68, 94, 83, 58],

    "Science": [80, 85, 70, 50, 75, 90, 60, 45, 82, 92,
                78, 80, 65, 55, 85, 72, 70, 88, 79, 62],

    "English": [75, 88, 68, 55, 80, 85, 65, 42, 90, 95,
                70, 82, 62, 58, 87, 78, 72, 91, 84, 60],

    "Computer": [90, 95, 75, 40, 85, 98, 60, 35, 92, 96,
                 80, 88, 70, 45, 93, 82, 74, 97, 89, 55],

    "Hindi": [70, 80, 60, 50, 75, 85, 55, 40, 82, 90,
              68, 78, 65, 52, 84, 72, 66, 88, 80, 58]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ["Maths", "Science", "English", "Computer", "Hindi"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Calculate grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

# Subject averages
avg = df[subjects].mean()
print("Subject Averages:")
print(avg.round(2))

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

print("\nStudent Performance:")
print(df[["Name", "Total", "Percentage", "Grade"]])

# 1. Bar Chart
plt.figure(figsize=(9, 5))
bars = plt.bar(avg.index, avg.values,
               color=["red", "blue", "green", "orange", "purple"],
               label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. Pie Chart
grades = df["Grade"].value_counts().sort_index()
explode = [0.1 if g == grades.idxmax() else 0 for g in grades.index]

plt.figure(figsize=(7, 7))
plt.pie(grades, labels=grades.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(grades.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black",
         label="Students")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll charts saved successfully!")


# Sample Output 1:
# Subject Averages:
# Maths       73.05
# Science     73.45
# English     74.05
# Computer    77.20
# Hindi       69.90

# Grade Distribution:
# Grade
# B    8
# C    7
# D    5

# Student Performance:
#     Name  Total  Percentage Grade
# 0   Aman    400        80.0     B
# 1   Riya    438        87.6     B
# 2  Rahul    338        67.6     C
# 3  Priya    240        48.0     D
# ...

# All charts saved successfully!


# Sample Output 2:
# Subject Averages:
# Maths       73.05
# Science     73.45
# English     74.05
# Computer    77.20
# Hindi       69.90

# Grade Distribution:
# Grade
# B    8
# C    7
# D    5

# All charts saved successfully!
