
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"

for file in DATA_DIR.glob("*.csv"):

    df = pd.read_csv(file)

    print("\nDataset:", file.name)

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nData type check completed!")

