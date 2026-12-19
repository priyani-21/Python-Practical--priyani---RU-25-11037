import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Python": [80, 70, 90, 60, 85],
    "Java": [75, 80, 85, 65, 90],
    "Math": [90, 85, 80, 70, 95]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Math"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 3

def grade(p):
    if p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)

# Bar Chart
df[subjects].mean().plot(kind="bar")
plt.title("Subject Average")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.savefig("bar.png")
plt.show()

# Pie Chart
df["Grade"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Grade Distribution")
plt.savefig("pie.png")
plt.show()

# Histogram
plt.hist(df["Percentage"])
plt.title("Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Students")
plt.savefig("histogram.png")
plt.show()