
from pathlib import Path
import pandas as pd

# Locate the project and raw orders file
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

orders = pd.read_csv(
    DATA_DIR / "orders.csv",
    low_memory=False
)

print("\n========== DATA QUALITY INVESTIGATION ==========\n")

# 1. Order status counts
print("\n1. ORDER STATUS COUNTS")
print(orders["status"].value_counts(dropna=False).to_string())

# 2. Source system counts
print("\n2. SOURCE SYSTEM COUNTS")
print(orders["source_system"].value_counts(dropna=False).to_string())

# 3. Test order counts
print("\n3. TEST ORDER COUNTS")
print(orders["is_test"].value_counts(dropna=False).to_string())

# 4. City spelling and capitalization variations
print("\n4. CITY VALUES AS STORED")
print(orders["city"].value_counts(dropna=False).to_string())

# 5. Rows with negative GMV
print("\n5. NEGATIVE GMV ROWS")
negative_gmv = orders[orders["gmv"] < 0]

print("Count:", len(negative_gmv))
print(
    negative_gmv[
        ["order_id", "status", "gmv", "discount", "created_at"]
    ].head(10).to_string(index=False)
)

# 6. Repeated order IDs
print("\n6. REPEATED ORDER IDs")

repeated_ids = orders[
    orders.duplicated(subset=["order_id"], keep=False)
].sort_values("order_id")

print("Rows involved:", len(repeated_ids))
print("Distinct repeated order IDs:", repeated_ids["order_id"].nunique())

print("\nFirst 20 repeated-order records:")
print(
    repeated_ids[
        ["order_id", "status", "gmv", "created_at", "source_system"]
    ].head(20).to_string(index=False)
)

# 7. Exact duplicate rows
print("\n7. EXACT DUPLICATE ROWS")
print("Count:", orders.duplicated().sum())

# 8. Missing delivery time by status
print("\n8. MISSING DELIVERY TIME BY STATUS")

print(
    orders.groupby("status")["delivered_minutes"]
    .apply(lambda x: x.isna().sum())
    .to_string()
)

# 9. Timestamp examples by source system
print("\n9. TIMESTAMP EXAMPLES BY SOURCE SYSTEM")

for source, group in orders.groupby("source_system"):
    print(f"\nSource system: {source}")
    print(group["created_at"].head(5).to_string(index=False))

# 10. Negative discount and delivery fee checks
print("\n10. NEGATIVE FINANCIAL VALUES")

print("Negative discounts:", (orders["discount"] < 0).sum())
print("Negative delivery fees:", (orders["delivery_fee"] < 0).sum())

print("\n========== INVESTIGATION COMPLETE ==========\n")
