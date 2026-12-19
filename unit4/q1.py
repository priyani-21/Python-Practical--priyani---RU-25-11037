from collections import Counter
from datetime import datetime

data = [
    "INFO Server started",
    "WARNING Low memory",
    "ERROR File missing",
    "INFO User login",
    "INFO Server running",
    "ERROR Connection failed",
    "WARNING High memory",
    "INFO Data received",
    "INFO Process started",
    "ERROR Database error",
    "INFO User logout",
    "WARNING Slow response",
    "INFO Server active",
    "ERROR Network error",
    "INFO Backup complete",
    "INFO File saved",
    "WARNING Disk space",
    "ERROR Login failed",
    "INFO System ready",
    "INFO Process complete"
]

with open("server.log", "w") as f:
    for line in data:
        f.write(line + "\n")

with open("server.log", "r") as f:
    content = f.readlines()

print("Total Lines:", len(content))

words = []
for line in content:
    words.extend(line.split())

print("Total Words:", len(words))
print("Total Characters:", sum(len(line) for line in content))

for level in ["INFO", "WARNING", "ERROR"]:
    count = sum(level in line for line in content)
    print(level, ":", count)

print("Top 5 Words:", Counter(words).most_common(5))

with open("report.txt", "w") as f:
    f.write("LOG ANALYSIS REPORT\n")
    f.write("Total Lines: " + str(len(content)))
    f.write("\nTotal Words: " + str(len(words)))

with open("audit.txt", "a") as f:
    f.write("\nExecuted: " + str(datetime.now()))

print("Report Generated Successfully")