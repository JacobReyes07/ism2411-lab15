import pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("data/clean_sales.csv")
df['order_date'] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = df["unit_price"] * df["quantity_sold"]
def ex(num):
    print(f"--- Exercise: {num} ---")
ex(1) 
# Which region drives the most revenue?
df2 = (df.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index())
plt.figure(figsize=(10, 5))
plt.bar(df2["region"], df2["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
print("Top region:", df2.iloc[0]["region"], f"${df2.iloc[0]['revenue']:,.0f}")
ex(2)
# How does revenue trend by month?
monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly['month'], monthly['revenue'], marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.xticks(range(1,13))
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
ex(3) 
# What does the order size distribution look like?
plt.figure(figsize=(8,5))
plt.hist(df["revenue"], bins=20, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/q3_distribution.png")
plt.show()
print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
# The order size distribution is heavily skewed left, this means less money than if it was skewed right.
ex(4)
# Which product categories sell the highest volume?
df3 = (df.groupby('product_category')['order_id'].count().sort_values(ascending=True).reset_index())
plt.figure(figsize=(10,5))
plt.bar(df3['product_category'], df3['order_id'])
plt.title("Number of Orders Per Category")
plt.xlabel('Product Categories')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
# This shows which categories sell the most. This is useful for a manager to figure out if any segment is underperforming.
ex(5)
# Which region drives the most revenue?
plt.figure(figsize=(10,5))
sns.barplot(data=df2, x='region', y='revenue', color="#fbbf24")
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.show()
# I found it easier to use the seaborn equivalent and much faster to learn how it works.
ex(6)
# How does the total revenue, total order count, and average order value of each region compare?
region_agg = (df.groupby('region').agg(total_revenue=("revenue", "sum"), total_order_count=("order_id", "count")).reset_index())
region_agg["average_order_value"] = (region_agg['total_revenue']/region_agg['total_order_count'])
print(region_agg)
# The North region has the highest average order value. The South region has the most orders.
ex(7)
# Self-Assessment 1
# Yes I think someone who looked at any of my charts would be able to figure that out very quickly.
# Self-Assessment 2
# Region 1 drove $600,000 in revenue.
# Revenue saw peaks in April, August, and December. It also saw low points in February, June, and September.
# The order size distribution is heavily concentrated on the low end with very few orders over $2000.
# Self-Assessment 3
# It was difficult to understand how the matplotlib pyplot worked and took me a very long time to figure out.
# The video and readings were helpful though.