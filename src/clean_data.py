
from pathlib import Path
import pandas as pd
import json

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_DIR / "data" / "raw" / "dataset"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. LOAD RAW DATA
# --------------------------------------------------

orders = pd.read_csv(
    RAW_DIR / "orders.csv",
    low_memory=False
)

# Count exact duplicates in the original raw data
raw_exact_duplicates = int(orders.duplicated().sum())

raw_rows = len(orders)

print("\n========== DATA CLEANING STARTED ==========\n")
print("Original rows:", raw_rows)

# --------------------------------------------------
# 3. STANDARDIZE CITY NAMES
# --------------------------------------------------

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

orders["city"] = (
    orders["city"]
    .str.strip()
    .str.lower()
    .map(city_mapping)
)

if orders["city"].isna().any():
    raise ValueError("Unmapped city values found!")

print("City standardization: completed")

# --------------------------------------------------
# 4. CONVERT TIMESTAMPS TO IST
# --------------------------------------------------

orders["created_at_ist"] = pd.Series(
    pd.NaT,
    index=orders.index,
    dtype="datetime64[ns, Asia/Kolkata]"
)

app_mask = orders["source_system"] == "app"
legacy_mask = orders["source_system"] == "legacy_pos"

# App timestamps are already in IST.
orders.loc[app_mask, "created_at_ist"] = (
    pd.to_datetime(
        orders.loc[app_mask, "created_at"]
    ).dt.tz_localize("Asia/Kolkata")
)

# Legacy POS timestamps are in UTC.
orders.loc[legacy_mask, "created_at_ist"] = (
    pd.to_datetime(
        orders.loc[legacy_mask, "created_at"],
        utc=True
    ).dt.tz_convert("Asia/Kolkata")
)

if orders["created_at_ist"].isna().any():
    raise ValueError("Some timestamps could not be converted!")

print("Timestamp conversion: completed")

# --------------------------------------------------
# 5. REMOVE DUPLICATE ORDER REPRESENTATIONS
# --------------------------------------------------

exact_duplicates = raw_exact_duplicates

duplicate_order_rows = int(
    orders.duplicated(subset="order_id").sum()
)

orders = orders.drop_duplicates(
    subset="order_id",
    keep="first"
).copy()

deduplicated_rows = len(orders)

print("Exact duplicate rows detected:", exact_duplicates)
print("Extra rows removed by order ID:", duplicate_order_rows)
print("Rows after deduplication:", deduplicated_rows)

# Confirm one row per order ID.
if orders["order_id"].duplicated().any():
    raise ValueError("Duplicate order IDs remain!")

# --------------------------------------------------
# 6. EXCLUDE TEST ORDERS
# --------------------------------------------------

test_orders = orders[orders["is_test"] == True].copy()

business_orders = orders[
    orders["is_test"] == False
].copy()

print("Test orders excluded:", len(test_orders))
print("Non-test rows remaining:", len(business_orders))

# --------------------------------------------------
# 7. SEPARATE BUSINESS RECORD TYPES
# --------------------------------------------------

delivered_orders = business_orders[
    business_orders["status"] == "DELIVERED"
].copy()

refunds = business_orders[
    business_orders["status"] == "REFUNDED"
].copy()

cancelled_orders = business_orders[
    business_orders["status"] == "CANCELLED"
].copy()

print("Delivered orders:", len(delivered_orders))
print("Refund records:", len(refunds))
print("Cancelled orders:", len(cancelled_orders))

# Refund order IDs have a -R suffix.
refunds["original_order_id"] = (
    refunds["order_id"].str.replace(r"-R$", "", regex=True)
)

# --------------------------------------------------
# 8. SAVE CLEANED DATASETS
# --------------------------------------------------

orders.to_parquet(
    PROCESSED_DIR / "orders_deduplicated.parquet",
    index=False
)

business_orders.to_parquet(
    PROCESSED_DIR / "business_orders.parquet",
    index=False
)

delivered_orders.to_parquet(
    PROCESSED_DIR / "delivered_orders.parquet",
    index=False
)

refunds.to_parquet(
    PROCESSED_DIR / "refunds.parquet",
    index=False
)

cancelled_orders.to_parquet(
    PROCESSED_DIR / "cancelled_orders.parquet",
    index=False
)

# --------------------------------------------------
# 9. CREATE CLEANING AUDIT
# --------------------------------------------------

audit = pd.DataFrame([
    {
        "step": "Original raw data",
        "rows": raw_rows
    },
    {
        "step": "Exact duplicate rows detected",
        "rows": exact_duplicates
    },
    {
        "step": "Extra rows removed by order ID",
        "rows": duplicate_order_rows
    },
    {
        "step": "Rows after deduplication",
        "rows": deduplicated_rows
    },
    {
        "step": "Test orders excluded",
        "rows": len(test_orders)
    },
    {
        "step": "Non-test rows remaining",
        "rows": len(business_orders)
    },
    {
        "step": "Delivered orders",
        "rows": len(delivered_orders)
    },
    {
        "step": "Refund records",
        "rows": len(refunds)
    },
    {
        "step": "Cancelled orders",
        "rows": len(cancelled_orders)
    }
])

audit.to_csv(
    PROCESSED_DIR / "cleaning_audit.csv",
    index=False
)

print("\nCLEANING AUDIT")
print(audit.to_string(index=False))

print("\nProcessed files saved in:", PROCESSED_DIR)

print("\n========== DATA CLEANING COMPLETE ==========\n")
