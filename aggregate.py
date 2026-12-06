# ISM2411 Lab 15 — Aggregate & Chart
# Name: Dylan Wendel
# ==================================================
# REFLECTION QUESTIONS
# ==================================================

# 1. The charts show the main findings through their
# titles, labels, and data. They make it easier to compare
# revenue between regions, monthly trends, and order sizes.
# The charts have clear labels and titles that help explain
# the information.

# 2. Revenue by region:
# [TOP REGION] generated $[AMOUNT] in revenue.
#
# Monthly revenue:
# [PEAK MONTH] was the highest month, with revenue
# [PERCENTAGE]% above average.
#
# Order size:
# The average order was $[MEAN], and the median
# order was $[MEDIAN].

# 3. The most difficult part of this lab was learning
# how to group data and create different types of charts.
# I learned how to analyze sales data and communicate
# business findings using visualizations.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the sales dataset
df = pd.read_csv("data/clean_sales.csv")

# Convert order_date into datetime format
df["order_date"] = pd.to_datetime(df["order_date"])

# ==================================================
# EXERCISE 1 - Q1: Revenue by Region
# ==================================================

# Calculate total revenue for each region
region_revenue = df.groupby("region")["revenue"].sum().reset_index()

# Sort revenue from highest to lowest
region_revenue = region_revenue.sort_values("revenue", ascending=False)

# Create a bar chart using Seaborn
plt.figure(figsize=(10, 6))
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

# Save the chart
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
plt.close()

# State the top region and its revenue
top_region = region_revenue.iloc[0]
print(f"Q1: {top_region['region']} generated the highest revenue at ${top_region['revenue']:,.2f}.")

# ==================================================
# EXERCISE 2 - Q2: Monthly Revenue Trend
# ==================================================

# Extract month from order_date
df["month"] = df["order_date"].dt.month

# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum()

# Include all 12 months, even if a month has no orders
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

# Create a line chart with markers
plt.figure(figsize=(10, 6))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()

# Save the chart
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
plt.close()

# Find peak month and percentage above average
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

month_names = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

print(
    f"Q2: {month_names[peak_month - 1]} was the peak month, "
    f"with revenue {percentage_above_average:.2f}% above average."
)

# ==================================================
# EXERCISE 3 - Q3: Order Size Distribution
# ==================================================

# Calculate mean and median order revenue
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

# Create a histogram
plt.figure(figsize=(10, 6))
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

# Save the chart
plt.savefig("charts/q3_order_distribution.png")
plt.show()
plt.close()

# Print mean and median
print(f"Q3: Mean order size: ${mean_order:.2f}")
print(f"Q3: Median order size: ${median_order:.2f}")

# Determine distribution shape
skewness = df["revenue"].skew()

if skewness > 0.5:
    print("Q3: The distribution is right-skewed. The median is useful because large orders can pull the mean upward.")
elif skewness < -0.5:
    print("Q3: The distribution is left-skewed. The median is useful because unusually small orders can pull the mean downward.")
else:
    print("Q3: The distribution is approximately symmetric. The mean is a useful measure of typical order size.")

# ==================================================
# EXERCISE 4 - Q4: Your Own Business Question
# ==================================================

# Business question: How does the spread of order sizes
# differ between regions?
# A boxplot is appropriate because it compares the
# distribution, median, and outliers across categories.

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="region", y="revenue", color="lightblue")

plt.title("Order Revenue Distribution by Region")
plt.xlabel("Region")
plt.ylabel("Order Revenue ($)")
plt.tight_layout()

# Save the custom chart
plt.savefig("charts/q4_custom.png")
plt.show()
plt.close()

# ==================================================
# EXERCISE 5 - Seaborn Version
# ==================================================

# Q1 uses Seaborn instead of Matplotlib.
# Seaborn provides a cleaner statistical chart with less code.

# ==================================================
# EXERCISE 6 - Multiple Aggregations
# ==================================================

# Calculate total revenue and order count per region
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

# Print the resulting DataFrame
print("\nQ6: Revenue and Order Count by Region")
print(region_summary)

# Find region with most orders
most_orders = region_summary.loc[region_summary["order_count"].idxmax()]

# Find region with highest average order value
highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(
    f"Region with the most orders: {most_orders['region']} "
    f"({most_orders['order_count']} orders)"
)

print(
    f"Region with the highest average order value: {highest_aov['region']} "
    f"(${highest_aov['average_order_value']:.2f})"
)

# ==================================================
# EXERCISE 7 - Notebook Tidy-Up
# ==================================================

# This lab uses a Python script instead of Jupyter.
# Each exercise has a section comment describing its purpose.

print("\nAll Lab 15 exercises completed!")