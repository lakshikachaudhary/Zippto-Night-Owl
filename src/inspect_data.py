
from pathlib import Path
import pandas as pd
import json

# Project folder and dataset location
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

# CSV files to inspect
csv_files = [
    "orders.csv",
    "customers.csv",
    "stores.csv",
    "riders.csv",
    "experiment_assignment.csv",
    "cost_rider_by_hour.csv"
]

print("\n========== DATASET INSPECTION ==========\n")

for filename in csv_files:
    file_path = DATA_DIR / filename

    print(f"\n--- {filename} ---")

    # Read the CSV file
    df = pd.read_csv(file_path, low_memory=False)

    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Column names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes.to_string())

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

    print("\nFirst 3 rows:")
    print(df.head(3).to_string(index=False))

    print("\nExact duplicate rows:", df.duplicated().sum())

# Inspect the cost configuration
print("\n--- cost_sheet.json ---")

with open(DATA_DIR / "cost_sheet.json", "r", encoding="utf-8") as file:
    cost_data = json.load(file)

print(json.dumps(cost_data, indent=4))

print("\n========== INSPECTION COMPLETE ==========\n")
