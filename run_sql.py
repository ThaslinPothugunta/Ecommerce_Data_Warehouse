
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

query = """
SELECT SUM(line_total) AS total_revenue
FROM order_items;
"""

cursor.execute(query)

result = cursor.fetchone()

print("Total E-commerce Revenue:", result[0])

conn.close()
