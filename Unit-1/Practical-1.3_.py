# Immutable Student Gradebook Analytics

n = int(input("Enter number of students: "))
st = []

for i in range(n):
    print("\nStudent", i + 1)
    r = int(input("Enter roll number: "))
    name = input("Enter name: ")

    m = tuple(float(input("Enter marks: ")) for j in range(4))
    st.append((r, name, m))

st = tuple(st)

print("\n----- STUDENT GRADEBOOK -----")

rank = []
sub = [0] * 4
passed = 0

for r, name, m in st:
    total = sum(m)
    per = total / 4

    if per >= 90:
        g = "A"
    elif per >= 75:
        g = "B"
    elif per >= 60:
        g = "C"
    elif per >= 40:
        g = "D"
    else:
        g = "F"

    if all(x >= 40 for x in m):
        passed += 1

    for j in range(4):
        sub[j] += m[j]

    rank.append((name, per))

    print(f"\nRoll No: {r} | Name: {name}")
    print(f"Total: {total:.2f} | Percentage: {per:.2f}% | Grade: {g}")

top = max(st, key=lambda x: sum(x[2]))
low = min(st, key=lambda x: sum(x[2]))

print("\n----- CLASS ANALYTICS -----")
print("Class Topper:", top[1], "-", sum(top[2]) / 4, "%")
print("Lowest Scorer:", low[1], "-", sum(low[2]) / 4, "%")

print("\nSubject-wise Averages:")
for j in range(4):
    print(f"Subject {j+1}: {sub[j]/n:.2f}")

print("\nStudents Passing All Subjects:", passed)

rank.sort(key=lambda x: x[1], reverse=True)
ranked = tuple(name for name, per in rank)

print("\nRanked Student Names:", ranked)


# Sample Output 1:
# Enter number of students: 3

# Student 1
# Enter roll number: 101
# Enter name: Aman
# Enter marks: 90
# Enter marks: 85
# Enter marks: 95
# Enter marks: 80

# Student 2
# Enter roll number: 102
# Enter name: Riya
# Enter marks: 75
# Enter marks: 80
# Enter marks: 70
# Enter marks: 85

# Student 3
# Enter roll number: 103
# Enter name: Rahul
# Enter marks: 60
# Enter marks: 55
# Enter marks: 65
# Enter marks: 70

# ----- STUDENT GRADEBOOK -----

# Roll No: 101 | Name: Aman
# Total: 350.00 | Percentage: 87.50% | Grade: B

# Roll No: 102 | Name: Riya
# Total: 310.00 | Percentage: 77.50% | Grade: B

# Roll No: 103 | Name: Rahul
# Total: 250.00 | Percentage: 62.50% | Grade: C

# ----- CLASS ANALYTICS -----
# Class Topper: Aman - 87.5 %
# Lowest Scorer: Rahul - 62.5 %

# Subject-wise Averages:
# Subject 1: 75.00
# Subject 2: 73.33
# Subject 3: 76.67
# Subject 4: 78.33

# Students Passing All Subjects: 3

# Ranked Student Names: ('Aman', 'Riya', 'Rahul')


# Sample Output 2:
# Enter number of students: 2

# Student 1
# Enter roll number: 201
# Enter name: Priya
# Enter marks: 95
# Enter marks: 92
# Enter marks: 88
# Enter marks: 90

# Student 2
# Enter roll number: 202
# Enter name: Karan
# Enter marks: 30
# Enter marks: 45
# Enter marks: 50
# Enter marks: 35

# ----- STUDENT GRADEBOOK -----

# Roll No: 201 | Name: Priya
# Total: 365.00 | Percentage: 91.25% | Grade: A

# Roll No: 202 | Name: Karan
# Total: 160.00 | Percentage: 40.00% | Grade: D

# ----- CLASS ANALYTICS -----
# Class Topper: Priya - 91.25 %
# Lowest Scorer: Karan - 40.0 %

# Subject-wise Averages:
# Subject 1: 62.50
# Subject 2: 68.50
# Subject 3: 69.00
# Subject 4: 62.50

# Students Passing All Subjects: 1

# Ranked Student Names: ('Priya', 'Karan')
