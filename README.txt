PROJECT 10 — SALES DATA REPORT WITH PANDAS

This project follows the InternCircle Project 10 learner guide.

WHAT IS INCLUDED
1. sales.csv — sample sales data with 75 rows, five products and three months.
   It intentionally contains a few incorrect or missing values for cleaning practice.
2. sales_report.py — complete Python script.
3. summary.csv — product-wise revenue, units and transaction count.
4. monthly_summary.csv — monthly revenue and units.
5. cleaned_sales.csv — cleaned records with calculated revenue.
6. revenue_by_product.png — bar chart of revenue by product.
7. revenue_by_month.png — line chart of revenue by month.
8. findings.txt — data-based insights and recommendation.

HOW TO RUN
1. Install Python 3.
2. Open a terminal in this folder.
3. Install dependencies:
       pip install pandas matplotlib
4. Run:
       python sales_report.py

The script reads sales.csv from the same folder and regenerates the summaries,
charts and findings file.

DATA NOTE
The dataset is synthetic sample data created for learning. It does not contain
real customer information. The intentional bad values are documented in the
script's cleaning logic and findings note.
