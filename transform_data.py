
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "Data"
OUTPUT_DIR = BASE_DIR / "Cleaned_Data"

# Create output folder
OUTPUT_DIR.mkdir(exist_ok=True)

# Read and clean all CSV files
for file in DATA_DIR.glob("*.csv"):

    df = pd.read_csv(file)

    print("\nProcessing:", file.name)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Remove extra spaces from text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # Convert date columns
    for column in df.columns:
        if "date" in column.lower():
            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    # Save cleaned data
    output_file = OUTPUT_DIR / file.name

    df.to_csv(output_file, index=False)

    print("Original records:", len(pd.read_csv(file)))
    print("Cleaned records:", len(df))
    print("Saved:", output_file)

print("\nAll datasets transformed successfully!")
