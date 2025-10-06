# create_db.py
import sqlite3

conn = sqlite3.connect("sales_data.db")
cur = conn.cursor()

# Create table (drop if exists for repeatability)
cur.execute("DROP TABLE IF EXISTS sales")
cur.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date TEXT,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")

# Insert sample data
rows = [
    ("2025-09-01", "T-shirt", 10, 9.99),
    ("2025-09-02", "T-shirt", 5, 9.99),
    ("2025-09-03", "Mug", 8, 5.50),
    ("2025-09-05", "Cap", 4, 7.25),
    ("2025-09-06", "Mug", 12, 5.50),
    ("2025-09-07", "T-shirt", 7, 9.99),
    ("2025-09-08", "Cap", 10, 7.25),
    ("2025-09-09", "Notebook", 6, 3.00)
]

cur.executemany("INSERT INTO sales(sale_date, product, quantity, price) VALUES (?, ?, ?, ?)", rows)
conn.commit()
conn.close()
print("sales_data.db created with sample data.")
