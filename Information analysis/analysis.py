import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load Dataset
# -----------------------------
df = pd.read_csv("superstore.csv", encoding="latin1")

print("First 5 rows:")
print(df.head())

print("\nColumns in dataset:")
print(df.columns)

# -----------------------------
# 2. Convert Dates (mixed formats fix)
# -----------------------------
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="mixed",
    dayfirst=True
)

# -----------------------------
# 3. Sales & Profit by Category
# -----------------------------
print("\nTotal Sales and Profit by Category:")
category_summary = df.groupby("Category")[["Sales", "Profit"]].sum()
print(category_summary)

# -----------------------------
# 4. Top 5 States by Sales
# -----------------------------
print("\nTop 5 States by Sales:")
top_states = df.groupby("State")["Sales"] \
               .sum() \
               .sort_values(ascending=False) \
               .head()

print(top_states)

# -----------------------------
# 5. Monthly Sales Trend
# -----------------------------
df["Month"] = df["Order Date"].dt.month_name()

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_sales = df.groupby("Month")["Sales"].sum().reindex(month_order)

print("\nMonthly Sales:")
print(monthly_sales)

# Plot Monthly Sales
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# -----------------------------
# 6. Profit by Category Chart
# -----------------------------
category_summary["Profit"].plot(kind="bar")
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("profit_by_category.png")
plt.show()

# -----------------------------
# 7. Discount vs Profit Analysis
# -----------------------------
print("\nAverage Profit by Discount Level:")
discount_profit = df.groupby("Discount")["Profit"].mean()
print(discount_profit)

discount_profit.plot()
plt.title("Discount vs Average Profit")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.tight_layout()
plt.savefig("discount_vs_profit.png")
plt.show()

# -----------------------------
# 8. Loss-Making Sub-Categories
# -----------------------------
loss_df = df[df["Profit"] < 0]

print("\nLoss-Making Sub-Categories:")
print(loss_df["Sub-Category"].value_counts())

# -----------------------------
# Key Business Insights:
# -----------------------------
# 1. Technology generates highest overall profit
# 2. Heavy discounts often lead to losses
# 3. Certain sub-categories repeatedly incur losses
# 4. Sales peak in festive/end-of-year months
