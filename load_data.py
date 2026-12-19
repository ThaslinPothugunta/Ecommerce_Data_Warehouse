
import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CLEANED_DIR = BASE_DIR / "Cleaned_Data"
DB_PATH = BASE_DIR / "Database" / "ecommerce.db"

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Load all cleaned CSV files
for file in CLEANED_DIR.glob("*.csv"):

    df = pd.read_csv(file)

    # Get table name from filename
    table_name = file.stem

    # Insert data into SQLite
    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    print(f"{table_name} loaded successfully!")
    print(f"Records inserted: {len(df)}")

conn.close()

print("\nAll datasets loaded successfully!")
