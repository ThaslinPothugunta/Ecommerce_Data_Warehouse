
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"

for file in DATA_DIR.glob("*.csv"):

    df = pd.read_csv(file)

    print("\nDataset:", file.name)

    duplicates = df.duplicated().sum()

    print("Total records:", len(df))
    print("Duplicate rows:", duplicates)

    if duplicates == 0:
        print("No duplicate records found.")
    else:
        print("Duplicate records detected.")

print("\nDuplicate check completed!")
