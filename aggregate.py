# 1: Most of my charts show the main findings, but some could be clearer. I could improve the titles and labels so someone looking at them can quickly understand what the data is showing.
# 2: Chart 1: The region with the highest revenue generated the most sales compared to the other regions.
# 2: Chart 2: December was the peak sales month, showing that sales were highest at the end of the year.
# 2: Chart 3: The region with the most orders had the highest order count compared to the other regions.
# 3: The most difficult part was figuring out how to organize the data and create charts that clearly communicate the results. I also had some trouble with coding and getting everything to run correctly. I feel more comfortable with the process now, but I still need more practice interpreting the data and explaining my findings.


# Exercise 1 
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)

print(revenue_by_region)

# Q1: Revenue by Region
# Business Question: Which region generates the most revenue?
plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"], color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()


# Exercise 2 - December was the peak revenue month, generating 26.48% more revenue than the average monthly revenue

df["order_date"] = pd.to_datetime(df["order_date"])

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

average_revenue = monthly_revenue["revenue"].mean()
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]

percentage_above_average = ((peak_month["revenue"] - average_revenue) / average_revenue) * 100

print(monthly_revenue)
print("Peak month:", int(peak_month["month"]))
print("Percentage above average:", round(percentage_above_average, 2), "%")

# Q2: Monthly Sales Trends
# Business Question: Which month has the highest sales?
plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o", color="green")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# Exercise 3 - The distribution is right-skewed because a small number of high-revenue orders increase the mean above the median. A business analyst should use the median because it better represents a typical order size without being heavily affected by unusually large orders

median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()

print("Median order size:", round(median_revenue, 2))
print("Mean order size:", round(mean_revenue, 2))

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.show()


# Exercise 4

category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)

print(category_revenue)
# Q4: Product Category Performance
# Business Question: How does revenue vary by product category?
# A bar chart is appropriate because it makes comparing revenue across product categories easy.
plt.figure(figsize=(9, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="teal")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()


# Exercise 5

import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(data=df, x="region", y="revenue")

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.show()


# Exercise 6

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

print(region_summary)

# The region with the most orders has the highest order_count.
# The region with the highest average order value has the highest total_revenue / order_count.

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)

# Exercise 7

