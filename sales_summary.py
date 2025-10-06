# sales_summary.py
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1) Connect
conn = sqlite3.connect("sales_data.db")

# 2) SQL: total qty and revenue by product
query = """
SELECT
    product,
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""

# 3) Load into pandas
df = pd.read_sql_query(query, conn)

# 4) Print results
print("Sales summary by product:")
print(df.to_string(index=False))

# 5) Plot a simple bar chart for revenue
ax = df.plot(kind='bar', x='product', y='revenue', legend=False)
ax.set_ylabel("Revenue (local currency)")
ax.set_title("Revenue by Product")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("sales_revenue_by_product.png", dpi=150)
plt.show()

conn.close()
