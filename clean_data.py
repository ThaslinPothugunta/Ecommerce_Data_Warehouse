
import sqlite3

# Connect to database
connection = sqlite3.connect("database/ecommerce.db")
cursor = connection.cursor()

tables = ["customers", "products", "orders", "order_items"]

print("ECOMMERCE DATA QUALITY REPORT")
print("=" * 40)

for table in tables:

    print("\nTable:", table)

    # Total records
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    total = cursor.fetchone()[0]

    print("Total records:", total)

    # Duplicate primary keys
    primary_keys = {
        "customers": "customer_id",
        "products": "product_id",
        "orders": "order_id",
        "order_items": "order_item_id"
    }

    pk = primary_keys[table]

    cursor.execute(f"""
        SELECT COUNT(*) FROM (
            SELECT {pk}
            FROM {table}
            GROUP BY {pk}
            HAVING COUNT(*) > 1
        )
    """)

    duplicates = cursor.fetchone()[0]
    print("Duplicate IDs:", duplicates)

    # Missing values
    cursor.execute(f"PRAGMA table_info({table})")
    columns = cursor.fetchall()

    for column in columns:
        column_name = column[1]

        cursor.execute(f"""
            SELECT COUNT(*)
            FROM {table}
            WHERE {column_name} IS NULL
               OR TRIM(CAST({column_name} AS TEXT)) = ''
        """)

        missing = cursor.fetchone()[0]

        if missing > 0:
            print(column_name, "missing values:", missing)

    if duplicates == 0:
        print("No duplicate IDs found.")

print("\nData quality check completed!")

connection.close()
