
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

orders = pd.read_csv(DATA_DIR / "orders.csv", low_memory=False)
customers = pd.read_csv(DATA_DIR / "customers.csv")
stores = pd.read_csv(DATA_DIR / "stores.csv")
riders = pd.read_csv(DATA_DIR / "riders.csv")
assignments = pd.read_csv(DATA_DIR / "experiment_assignment.csv")

print("\n========== UNMATCHED RECORD VERIFICATION ==========\n")

# Identify orders whose customer IDs are absent from customers.csv.
unknown_customer = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
].copy()

print("Unmatched customer rows:", len(unknown_customer))
print("\nTest-order flag for unmatched rows:")
print(unknown_customer["is_test"].value_counts(dropna=False).to_string())

print("\nStatus of unmatched rows:")
print(unknown_customer["status"].value_counts(dropna=False).to_string())

print("\nUnique unmatched customer IDs:",
      unknown_customer["customer_id"].nunique())

print("\nUnmatched rows by source system:")
print(unknown_customer["source_system"].value_counts().to_string())

# Check whether all unmatched rows are test orders.
print(
    "\nAre all unmatched customer rows test orders?",
    unknown_customer["is_test"].all()
)

# Check whether any test orders have valid customer records.
test_orders = orders[orders["is_test"]]

print("\nTotal test-order rows:", len(test_orders))
print(
    "Test-order rows with known customers:",
    test_orders["customer_id"].isin(customers["customer_id"]).sum()
)

# Check order city against the referenced store and rider cities.
order_store = orders.merge(
    stores,
    on="store_id",
    how="left",
    suffixes=("_order", "_store")
)

order_rider = orders.merge(
    riders,
    on="rider_id",
    how="left",
    suffixes=("_order", "_rider")
)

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

order_city = orders["city"].str.strip().str.lower().map(city_mapping)

store_city = order_store["city_store"].str.strip().str.lower().map(city_mapping)
rider_city = order_rider["city_rider"].str.strip().str.lower().map(city_mapping)

print("\nORDER VS STORE CITY MISMATCHES:",
      (order_city != store_city).sum())

print("ORDER VS RIDER CITY MISMATCHES:",
      (order_city != rider_city).sum())

# Compare order city with customer city for known customers.
known_customer_orders = orders[
    orders["customer_id"].isin(customers["customer_id"])
].merge(
    customers,
    on="customer_id",
    how="left",
    suffixes=("_order", "_customer")
)

order_city_known = (
    known_customer_orders["city_order"]
    .str.strip().str.lower().map(city_mapping)
)

customer_city = (
    known_customer_orders["city_customer"]
    .str.strip().str.lower().map(city_mapping)
)

print(
    "\nORDER VS CUSTOMER CITY MISMATCHES:",
    (order_city_known != customer_city).sum()
)

print("\n========== VERIFICATION COMPLETE ==========\n")
