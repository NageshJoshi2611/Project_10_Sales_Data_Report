"""
Project 10: Sales Data Report with Pandas
Run: python sales_report.py
The script reads sales.csv from the same folder, cleans the data,
calculates revenue, creates summaries and charts, and writes findings.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales.csv"

# 1. Load and inspect the original CSV.
df = pd.read_csv(INPUT_FILE)
print("First five rows:")
print(df.head())
print("\nData information:")
df.info()
print("\nNumeric description before cleaning:")
print(df.describe(include="all"))

original_rows = len(df)

# 2. Convert columns to appropriate data types.
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# 3. Remove records that cannot be used for revenue calculations.
# Rows with missing/invalid date, quantity, or price are excluded.
before_drop = len(df)
df = df.dropna(subset=["date", "quantity", "price"]).copy()
df = df[df["quantity"] > 0]
df = df[df["price"] >= 0]
cleaned_rows = len(df)
removed_rows = before_drop - cleaned_rows

# 4. Calculate revenue for each sales record.
df["revenue"] = df["quantity"] * df["price"]
df["month"] = df["date"].dt.to_period("M").astype(str)

# 5. Summarise revenue and units by product and revenue by month.
by_product = (
    df.groupby("product", as_index=False)
      .agg(total_units=("quantity", "sum"),
           total_revenue=("revenue", "sum"),
           transactions=("product", "size"))
      .sort_values("total_revenue", ascending=False)
)
by_month = (
    df.groupby("month", as_index=False)
      .agg(total_revenue=("revenue", "sum"),
           total_units=("quantity", "sum"))
      .sort_values("month")
)

by_product.to_csv(BASE_DIR / "summary.csv", index=False)
by_month.to_csv(BASE_DIR / "monthly_summary.csv", index=False)
df.to_csv(BASE_DIR / "cleaned_sales.csv", index=False)

# 6. Create and save a product revenue bar chart.
plt.figure(figsize=(9, 5))
plt.bar(by_product["product"], by_product["total_revenue"])
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(BASE_DIR / "revenue_by_product.png", dpi=160)
plt.close()

# 7. Create and save a monthly revenue line chart.
plt.figure(figsize=(8, 5))
plt.plot(by_month["month"], by_month["total_revenue"], marker="o")
plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "revenue_by_month.png", dpi=160)
plt.close()

# 8. Write three data-based insights and one recommendation.
best_product = by_product.iloc[0]
best_month = by_month.loc[by_month["total_revenue"].idxmax()]
lowest_month = by_month.loc[by_month["total_revenue"].idxmin()]
total_revenue = df["revenue"].sum()
total_units = df["quantity"].sum()

findings = f"""PROJECT 10: SALES DATA REPORT WITH PANDAS
==========================================

Dataset overview
- Original records: {original_rows}
- Valid records used for analysis: {cleaned_rows}
- Records excluded: {removed_rows}
- Products: {df['product'].nunique()}
- Period covered: {df['date'].min():%d %b %Y} to {df['date'].max():%d %b %Y}
- Total units sold: {total_units:.0f}
- Total revenue: {total_revenue:,.2f}

Data cleaning decisions
- Converted date values using pandas to_datetime(errors='coerce').
- Converted quantity and price using to_numeric(errors='coerce').
- Invalid or missing date, quantity, and price values became missing values.
- Removed rows that could not be used to calculate revenue, and excluded non-positive quantities and negative prices.
- Kept the remaining valid records for summaries and charts.

Three insights
1. {best_product['product']} generated the highest product revenue
   ({best_product['total_revenue']:,.2f}) in the cleaned dataset.
2. {best_month['month']} was the strongest month, with revenue of
   {best_month['total_revenue']:,.2f}.
3. {lowest_month['month']} had the lowest monthly revenue
   ({lowest_month['total_revenue']:,.2f}); monthly performance therefore varied
   during the period.

Recommendation
Review stock availability and promotion plans for the highest-revenue product.
Compare the lower-performing month with the strongest month to identify
possible causes before changing prices or inventory.

Files produced
- summary.csv: product-wise revenue, units and transaction count
- monthly_summary.csv: month-wise revenue and units
- cleaned_sales.csv: cleaned transaction-level data with revenue
- revenue_by_product.png: product revenue bar chart
- revenue_by_month.png: monthly revenue line chart
"""
(BASE_DIR / "findings.txt").write_text(findings, encoding="utf-8")

print("\nProduct summary:")
print(by_product.to_string(index=False))
print("\nMonthly summary:")
print(by_month.to_string(index=False))
print(f"\nOriginal rows: {original_rows}; cleaned rows: {cleaned_rows}; removed: {removed_rows}")
print(f"Total revenue: {total_revenue:,.2f}")
