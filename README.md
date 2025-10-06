# Task 7 — Sales Summary (Data Analyst Internship)

Files:
- `sales_data.db` : SQLite database containing a `sales` table.
- `create_db.py` : Script to create the DB and insert sample data.
- `sales_summary.py` : Script that runs SQL via Python (pandas), prints results and plots revenue by product.
- `sales_revenue_by_product.png` : Output chart.

How I completed the task:
1. Created a SQLite DB and added sample sales rows.
2. Wrote SQL to aggregate quantity and revenue per product (`GROUP BY product`).
3. Used `pandas.read_sql_query` to load query results into a DataFrame.
4. Printed the DataFrame and plotted a bar chart using `matplotlib`.
