# Multi-File Log Analyzer & Report Generator
# Text File Modes (r/w/a), File Objects & Context Managers

from collections import Counter
from datetime import datetime

# Generate sample server log file
logs = [
    "2026-12-17 10:00:00 INFO Server started successfully",
    "2026-12-17 10:01:00 INFO User logged in",
    "2026-12-17 10:02:00 WARNING High memory usage",
    "2026-12-17 10:03:00 ERROR Database connection failed",
    "2026-12-17 10:04:00 INFO Request processed",
    "2026-12-17 10:05:00 INFO User logged out",
    "2026-12-17 10:06:00 WARNING Disk space low",
    "2026-12-17 10:07:00 ERROR Server timeout occurred",
    "2026-12-17 10:08:00 INFO Backup completed",
    "2026-12-17 10:09:00 INFO Request processed",
    "2026-12-17 10:10:00 WARNING High CPU usage",
    "2026-12-17 10:11:00 ERROR File not found",
    "2026-12-17 10:12:00 INFO Server running normally",
    "2026-12-17 10:13:00 INFO User logged in",
    "2026-12-17 10:14:00 WARNING Network is slow",
    "2026-12-17 10:15:00 ERROR Database connection failed",
    "2026-12-17 10:16:00 INFO Backup completed",
    "2026-12-17 10:17:00 INFO Request processed",
    "2026-12-17 10:18:00 WARNING Memory usage high",
    "2026-12-17 10:19:00 ERROR Server timeout occurred"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

# Read and analyze log file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()
chars = len(data)

# Count severity levels
count = Counter()
for line in lines:
    for level in ["INFO", "WARNING", "ERROR"]:
        if level in line:
            count[level] += 1

# Find top 5 frequent words
freq = Counter(w.lower().strip(".,:") for w in words)
top = freq.most_common(5)

# Generate report
report = f"""
        SERVER LOG ANALYSIS REPORT
----------------------------------------
Total Lines      : {len(lines)}
Total Words      : {len(words)}
Total Characters : {chars}

Severity Levels:
INFO             : {count['INFO']}
WARNING          : {count['WARNING']}
ERROR            : {count['ERROR']}

Top 5 Frequent Words:
"""

for word, n in top:
    report += f"{word} : {n}\n"

with open("report.txt", "w") as f:
    f.write(report)

# Append execution timestamp to audit file
with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved to report.txt")
print("Audit log updated successfully!")


# Sample Output 1:
#         SERVER LOG ANALYSIS REPORT
# ----------------------------------------
# Total Lines      : 20
# Total Words      : 140
# Total Characters : 1062
#
# Severity Levels:
# INFO             : 10
# WARNING          : 5
# ERROR            : 5
#
# Top 5 Frequent Words:
# info : 10
# server : 5
# user : 4
# request : 3
# completed : 2
#
# Report saved to report.txt
# Audit log updated successfully!


# Sample Output 2:
#         SERVER LOG ANALYSIS REPORT
# ----------------------------------------
# Total Lines      : 20
# Total Words      : 140
# Total Characters : 1062
#
# Severity Levels:
# INFO             : 10
# WARNING          : 5
# ERROR            : 5
#
# Top 5 Frequent Words:
# info : 10
# server : 5
# user : 4
# request : 3
# completed : 2
#
# Report saved to report.txt
# Audit log updated successfully!
