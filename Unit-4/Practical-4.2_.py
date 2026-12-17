# Structured Data ETL Pipeline (CSV -> JSON & XML)
# CSV, JSON, XML & HTML File Handling

import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Create CSV file
data = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 90, "Pass"],
    [3, "Rahul", "CSE", 65, "Pass"],
    [4, "Priya", "ECE", 45, "Fail"],
    [5, "Karan", "IT", 78, "Pass"],
    [6, "Neha", "ECE", 92, "Pass"],
    [7, "Arjun", "CSE", 55, "Pass"],
    [8, "Sneha", "IT", 40, "Fail"],
    [9, "Vijay", "ECE", 88, "Pass"],
    [10, "Meera", "CSE", 95, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(data)

# Read CSV file
with open("students.csv", "r") as f:
    records = list(csv.DictReader(f))

for r in records:
    r["ID"] = int(r["ID"])
    r["Score"] = int(r["Score"])

# Filter records with score >= 60
cleaned = [r for r in records if r["Score"] >= 60]

# Summary statistics
scores = [r["Score"] for r in records]
groups = {}

for r in records:
    groups.setdefault(r["Branch"], []).append(r["Score"])

print("Total Records:", len(records))
print("Mean Score:", round(statistics.mean(scores), 2))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

print("\nBranch-wise Count:")
for branch, marks in groups.items():
    print(branch, ":", len(marks))

# Export JSON
with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

# Export XML
root = ET.Element("Students")

for r in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in r.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML
html = """
<html>
<head>
<style>
table {
    border-collapse: collapse;
    width: 70%;
}
th, td {
    border: 1px solid black;
    padding: 8px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Report</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th></tr>
"""

for r in cleaned:
    html += "<tr>"
    for v in r.values():
        html += f"<td>{v}</td>"
    html += "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("\nFiltered Records:", len(cleaned))
print("JSON file created successfully!")
print("XML file created successfully!")
print("HTML report created successfully!")


# Sample Output 1:
# Total Records: 10
# Mean Score: 73.3
# Minimum Score: 40
# Maximum Score: 95
#
# Branch-wise Count:
# CSE : 4
# IT : 3
# ECE : 3
#
# Filtered Records: 8
# JSON file created successfully!
# XML file created successfully!
# HTML report created successfully!


# Sample Output 2:
# Total Records: 10
# Mean Score: 73.3
# Minimum Score: 40
# Maximum Score: 95
#
# Branch-wise Count:
# CSE : 4
# IT : 3
# ECE : 3
#
# Filtered Records: 8
# JSON file created successfully!
# XML file created successfully!
# HTML report created successfully!
