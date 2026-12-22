
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

orders = pd.read_csv(DATA_DIR / "orders.csv", low_memory=False)
customers = pd.read_csv(DATA_DIR / "customers.csv")
stores = pd.read_csv(DATA_DIR / "stores.csv")
riders = pd.read_csv(DATA_DIR / "riders.csv")
assignments = pd.read_csv(DATA_DIR / "experiment_assignment.csv")

city_mapping = {
    "mumbai": "Mumbai",
    "bombay": "Mumbai",
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "gurugram": "Gurugram",
    "gurgaon": "Gurugram",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad"
}

print("\n========== DIMENSION TABLE CHECKS ==========\n")

# 1. Check unique IDs in supporting tables.
tables = {
    "customers": (customers, "customer_id"),
    "stores": (stores, "store_id"),
    "riders": (riders, "rider_id"),
    "experiment assignments": (assignments, "customer_id")
}

for name, (table, key) in tables.items():
    print(f"\n{name.upper()}")
    print("Rows:", len(table))
    print("Unique IDs:", table[key].nunique())
    print("Duplicate IDs:", table[key].duplicated().sum())

# 2. Check city values in every table.
for name, table in [
    ("orders", orders),
    ("customers", customers),
    ("stores", stores),
    ("riders", riders)
]:
    print(f"\nCITY VALUES — {name.upper()}")
    print(table["city"].value_counts().to_string())

    normalized = (
        table["city"].str.strip().str.lower().map(city_mapping)
    )

    print("Unmapped city rows:", normalized.isna().sum())

# 3. Check whether order references exist in dimension tables.
print("\nORDER REFERENCE CHECKS")

checks = [
    ("customer_id", customers, "customer_id"),
    ("store_id", stores, "store_id"),
    ("rider_id", riders, "rider_id")
]

for order_column, dimension, dimension_column in checks:
    missing = ~orders[order_column].isin(dimension[dimension_column])

    print(
        f"Orders with unknown {order_column}:",
        missing.sum()
    )

# 4. Check experiment assignment coverage.
print("\nEXPERIMENT ASSIGNMENT COVERAGE")

print(
    "Orders whose customers have no assignment:",
    (~orders["customer_id"].isin(assignments["customer_id"])).sum()
)

print("\nEXPERIMENT GROUP COUNTS")
print(assignments["experiment_group"].value_counts().to_string())

print("\n========== CHECKS COMPLETE ==========\n")
