
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Database path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

# Connect to database
conn = sqlite3.connect(DB_PATH)

# Get best-selling products
query = """
SELECT
    p.product_name,
    SUM(oi.quantity) AS total_quantity_sold
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity_sold DESC
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)

conn.close()

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(df["product_name"], df["total_quantity_sold"])

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product Name")
plt.ylabel("Quantity Sold")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()
