
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

conn = sqlite3.connect(DB_PATH)

tables = [
    "customers",
    "products",
    "orders",
    "order_items"
]

print("SQLITE DATABASE VERIFICATION")
print("============================")

for table in tables:

    result = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    )

    count = result.fetchone()[0]

    print(f"{table}: {count} records")

conn.close()

print("\nDatabase verification completed!")
