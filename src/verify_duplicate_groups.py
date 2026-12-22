
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

df = pd.read_csv(DATA_DIR / "orders.csv", low_memory=False)

# Identify all rows belonging to repeated order IDs.
repeated = df[
    df.duplicated(subset="order_id", keep=False)
].copy()

# Keep one summary row per order ID.
summary = repeated.drop_duplicates(subset="order_id")

print("\n========== DUPLICATE GROUP SUMMARY ==========\n")

print("Repeated order IDs:", summary["order_id"].nunique())
print("\nStatus of repeated order IDs:")
print(summary["status"].value_counts().to_string())

print("\nTest-order flag of repeated order IDs:")
print(summary["is_test"].value_counts().to_string())

print("\nRepeated order IDs by source combination:")

source_combinations = (
    repeated.groupby("order_id")["source_system"]
    .agg(lambda x: " + ".join(sorted(set(x))))
)

print(source_combinations.value_counts().to_string())

print("\nRepeated rows by status:")
print(repeated["status"].value_counts().to_string())

print("\nRepeated rows by test flag:")
print(repeated["is_test"].value_counts().to_string())

print("\n========== CHECK COMPLETE ==========\n")
