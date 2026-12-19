import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],

    "Revenue": [1000, 1200, 1500, 1300, 1800, 2000,
                1700, 2200, 2500, 2300, 2600, 3000],

    "Expenses": [500, 600, 700, 650, 800, 900,
                 750, 1000, 1100, 950, 1200, 1300],

    "Advertising": [100, 150, 200, 180, 250, 300,
                    220, 350, 400, 320, 450, 500]
}

df = pd.DataFrame(data)

df["Profit"] = df["Revenue"] - df["Expenses"]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Line Plot
axes[0, 0].plot(df["Month"], df["Revenue"], label="Revenue")
axes[0, 0].plot(df["Month"], df["Expenses"], label="Expenses")
axes[0, 0].set_title("Revenue vs Expenses")
axes[0, 0].legend()

# Scatter Plot
axes[0, 1].scatter(df["Advertising"], df["Profit"])
axes[0, 1].set_title("Advertising vs Profit")

# Bar Chart
axes[1, 0].bar(df["Month"], df["Revenue"])
axes[1, 0].set_title("Monthly Sales")

# Histogram
axes[1, 1].hist(df["Revenue"])
axes[1, 1].set_title("Revenue Distribution")

plt.suptitle("Business Analytics Dashboard")
plt.tight_layout()
plt.savefig("dashboard.png", dpi=300)
plt.show()