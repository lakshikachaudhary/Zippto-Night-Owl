
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw" / "dataset"

df = pd.read_csv(DATA_DIR / "orders.csv", low_memory=False)

# Standardize city names for comparison only.
# We are not changing the original dataset.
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

df["city_normalized"] = (
    df["city"].str.strip().str.lower().map(city_mapping)
)

# Convert timestamps to IST for comparison.
def convert_to_ist(row):
    if row["source_system"] == "legacy_pos":
        return pd.to_datetime(
            row["created_at"], utc=True
        ).tz_convert("Asia/Kolkata")

    return pd.to_datetime(
        row["created_at"]
    ).tz_localize("Asia/Kolkata")

df["created_at_ist"] = df.apply(convert_to_ist, axis=1)

# Select repeated order IDs.
repeated = df[
    df.duplicated("order_id", keep=False)
].copy()

# Compare business fields after city normalization.
comparison_columns = [
    "customer_id",
    "store_id",
    "rider_id",
    "city_normalized",
    "status",
    "gmv",
    "discount",
    "delivery_fee",
    "promo_code",
    "promised_minutes",
    "delivered_minutes",
    "is_test"
]

# Count order IDs with differences in each field.
differences = (
    repeated.groupby("order_id")[comparison_columns]
    .nunique(dropna=False)
    .gt(1)
)

print("\n========== CONFLICT COLUMN ANALYSIS ==========\n")

print("Repeated order IDs:", repeated["order_id"].nunique())

print("\nOrder IDs with differences in each field:")
print(differences.sum().sort_values(ascending=False).to_string())

# Find IDs with no business-field differences.
conflict_ids = differences.any(axis=1)

print(
    "\nOrder IDs matching across all compared business fields:",
    (~conflict_ids).sum()
)

print(
    "Order IDs still having business-field conflicts:",
    conflict_ids.sum()
)

# Check whether every repeated ID occurs exactly twice.
print("\nOccurrences per repeated order ID:")
print(
    repeated.groupby("order_id").size()
    .value_counts()
    .sort_index()
    .to_string()
)

# Show examples of records with remaining conflicts.
remaining_ids = differences.index[conflict_ids][:10]

print("\nExamples of remaining conflicts:")
print(
    repeated[repeated["order_id"].isin(remaining_ids)][
        [
            "order_id",
            "source_system",
            "city",
            "city_normalized",
            "customer_id",
            "store_id",
            "rider_id",
            "status",
            "gmv",
            "discount",
            "delivery_fee",
            "is_test"
        ]
    ].sort_values("order_id").to_string(index=False)
)

# Check exact duplicate counts by source system.
print("\nExact duplicate rows:")
print("Duplicated rows (keep first):", df.duplicated().sum())
print("Rows belonging to duplicate groups:",
      df.duplicated(keep=False).sum())

print("\n========== ANALYSIS COMPLETE ==========\n")
