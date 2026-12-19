import pandas as pd
from pathlib import Path

# Get project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Data folder location
DATA_DIR = BASE_DIR / "Data"

# Read all CSV files
for file in DATA_DIR.glob("*.csv"):

    df = pd.read_csv(file)

    print("\nFile:", file.name)
    print("Total records:", len(df))

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nTotal missing values:",
          df.isnull().sum().sum())

print("\nMissing value check completed!")