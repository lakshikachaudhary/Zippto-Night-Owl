
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

df = pd.read_csv(DATA_DIR / "orders.csv", low_memory=False)

print("\n========== DUPLICATE VERIFICATION ==========\n")

# Interpret timestamps according to the source system.
def convert_to_ist(row):
    timestamp = row["created_at"]

    if row["source_system"] == "legacy_pos":
        return (
            pd.to_datetime(timestamp, utc=True)
            .tz_convert("Asia/Kolkata")
        )

    return (
        pd.to_datetime(timestamp)
        .tz_localize("Asia/Kolkata")
    )

df["created_at_ist"] = df.apply(convert_to_ist, axis=1)

# Find every record whose order ID appears more than once.
repeated = df[
    df.duplicated(subset=["order_id"], keep=False)
].copy()

# Fields that should agree for duplicate representations
# of the same business order.
comparison_columns = [
    "customer_id",
    "store_id",
    "rider_id",
    "city",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "promo_code",
    "promised_minutes",
    "delivered_minutes",
    "is_test"
]

# Count unique business versions within each order ID.
unique_versions = (
    repeated.groupby("order_id")[comparison_columns]
    .apply(lambda group: len(group.drop_duplicates()))
)

print("Repeated order IDs:", repeated["order_id"].nunique())

print(
    "Order IDs with matching business information:",
    (unique_versions == 1).sum()
)

print(
    "Order IDs with conflicting business information:",
    (unique_versions > 1).sum()
)

# Check whether duplicate timestamps agree after conversion.
timestamp_versions = (
    repeated.groupby("order_id")["created_at_ist"]
    .nunique()
)

print(
    "\nOrder IDs with matching IST timestamps:",
    (timestamp_versions == 1).sum()
)

print(
    "Order IDs with different IST timestamps:",
    (timestamp_versions > 1).sum()
)

# Show examples for manual verification.
print("\nFirst 15 repeated order IDs after timestamp conversion:")

print(
    repeated[
        [
            "order_id",
            "source_system",
            "created_at",
            "created_at_ist",
            "city",
            "gmv",
            "status"
        ]
    ]
    .sort_values("order_id")
    .head(30)
    .to_string(index=False)
)

# Check timestamp format consistency by source.
print("\nTimestamp format checks:")

for source, group in df.groupby("source_system"):
    has_z = group["created_at"].str.endswith("Z").sum()

    print(f"\n{source}")
    print("Total rows:", len(group))
    print("Rows ending in Z:", has_z)
    print("Rows without Z:", len(group) - has_z)

print("\n========== VERIFICATION COMPLETE ==========\n")
