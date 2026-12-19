
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"

# Read datasets
customers = pd.read_csv(DATA_DIR / "customers.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
orders = pd.read_csv(DATA_DIR / "orders.csv")
order_items = pd.read_csv(DATA_DIR / "order_items.csv")

# Check customer IDs in orders
invalid_customers = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
]

# Check order IDs in order_items
invalid_orders = order_items[
    ~order_items["order_id"].isin(orders["order_id"])
]

# Check product IDs in order_items
invalid_products = order_items[
    ~order_items["product_id"].isin(products["product_id"])
]

print("ECOMMERCE RELATIONSHIP VALIDATION")
print("================================")

print("Invalid customer references:", len(invalid_customers))
print("Invalid order references:", len(invalid_orders))
print("Invalid product references:", len(invalid_products))

if (
    len(invalid_customers) == 0
    and len(invalid_orders) == 0
    and len(invalid_products) == 0
):
    print("\nAll relationships are valid!")
else:
    print("\nInvalid relationships found!")

