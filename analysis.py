import pandas as pd
import matplotlib.pyplot as plt

# ==================================================
# SALES DATA ANALYSIS PROJECT
# ==================================================

# Load Dataset
df = pd.read_csv("data/SampleSuperstore.csv")

print("=" * 60)
print("SALES DATA ANALYSIS PROJECT")
print("=" * 60)

# ==================================================
# 1. CATEGORY-WISE SALES
# ==================================================

category_sales = df.groupby("Category")["Sales"].sum()

print("\nCATEGORY-WISE SALES")
print(category_sales)

highest_category = category_sales.idxmax()

print(
    f"\nBusiness Insight: "
    f"{highest_category} is the highest selling category."
)

# Category Chart
category_sales.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig("charts/category_sales.png")
plt.show()
plt.close()

# ==================================================
# 2. REGION-WISE PROFIT
# ==================================================

region_profit = df.groupby("Region")["Profit"].sum()

print("\nREGION-WISE PROFIT")
print(region_profit)

highest_region = region_profit.idxmax()

print(
    f"\nBusiness Insight: "
    f"{highest_region} generates the highest profit."
)

# Region Chart
region_profit.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()

plt.savefig("charts/regional_profit.png")
plt.show()
plt.close()

# ==================================================
# 3. TOP SUB-CATEGORIES BY SALES
# ==================================================

top_subcategories = (
    df.groupby("Sub-Category")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print("\nTOP SUB-CATEGORIES BY SALES")
print(top_subcategories)

print(
    f"\nBusiness Insight: "
    f"{top_subcategories.idxmax()} is the best-performing sub-category."
)

# Top 10 Sub-Categories Chart
top_subcategories.head(10).plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sub-Category")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig("charts/top_subcategories.png")
plt.show()
plt.close()

# ==================================================
# ADDITIONAL ANALYSIS
# ==================================================

top_states = (
    df.groupby("State")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTOP 10 STATES BY SALES")
print(top_states)

# Top States Chart
top_states.plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig("charts/top_states.png")
plt.show()
plt.close()

# ==================================================
# PROJECT SUMMARY
# ==================================================

print("\n" + "=" * 60)
print("PROJECT SUMMARY")
print("=" * 60)

print(f"Highest Selling Category : {highest_category}")
print(f"Most Profitable Region   : {highest_region}")
print(f"Best Sub-Category        : {top_subcategories.idxmax()}")

print("\nCharts generated successfully:")
print("- category_sales.png")
print("- regional_profit.png")
print("- top_subcategories.png")
print("- top_states.png")

print("\nProject completed successfully!")