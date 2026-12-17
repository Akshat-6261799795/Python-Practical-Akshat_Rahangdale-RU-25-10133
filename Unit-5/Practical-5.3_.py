# Executive Business Analytics Dashboard
# Figure/Axes, Styling, Legends, Subplots & Saving Plots

import pandas as pd
import matplotlib.pyplot as plt

# Create 12-month dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],

    "Revenue": [50000, 55000, 52000, 60000, 65000, 70000,
                68000, 75000, 80000, 85000, 90000, 95000],

    "Expenses": [30000, 32000, 31000, 35000, 38000, 40000,
                 39000, 42000, 45000, 47000, 50000, 52000],

    "Profit": [20000, 23000, 21000, 25000, 27000, 30000,
               29000, 33000, 35000, 38000, 40000, 43000],

    "Ad_Spend": [5000, 6000, 5500, 7000, 7500, 8000,
                 8500, 9000, 9500, 10000, 11000, 12000]
}

df = pd.DataFrame(data)

# Category-wise sales
categories = ["Electronics", "Clothing", "Food", "Furniture"]
sales = [250000, 180000, 150000, 120000]

# Order values
orders = [500, 700, 800, 900, 1000, 1200, 1500,
          1800, 2000, 2200, 2500, 3000, 3500,
          4000, 4500, 5000, 5500, 6000, 6500, 7000]

# Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 1. Line Plot
axes[0, 0].plot(df["Month"], df["Revenue"],
                marker="o", label="Revenue")
axes[0, 0].plot(df["Month"], df["Expenses"],
                marker="s", label="Expenses")
axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Amount (Rs.)")
axes[0, 0].legend()
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

# 2. Scatter Plot
axes[0, 1].scatter(df["Ad_Spend"], df["Profit"],
                   color="green", label="Profit")
axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend (Rs.)")
axes[0, 1].set_ylabel("Profit (Rs.)")
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.5)

# 3. Bar Chart
axes[1, 0].bar(categories, sales,
               color=["blue", "orange", "green", "red"],
               label="Sales")
axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_xlabel("Category")
axes[1, 0].set_ylabel("Sales (Rs.)")
axes[1, 0].legend()
axes[1, 0].grid(axis="y", alpha=0.5)

# 4. Histogram
axes[1, 1].hist(orders, bins=6, edgecolor="black",
                color="skyblue", label="Orders")
axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value (Rs.)")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].legend()
axes[1, 1].grid(axis="y", alpha=0.5)

# Main title and layout
fig.suptitle("Executive Business Analytics Dashboard",
             fontsize=16, fontweight="bold")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=300)
plt.show()

print("Dashboard created successfully!")
print("File saved as dashboard.png")

