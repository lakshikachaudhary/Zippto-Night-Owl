
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

orders = pd.read_parquet(
    ROOT / "data" / "processed" / "delivered_orders.parquet"
)

stores = pd.read_csv(
    ROOT / "data" / "raw" / "dataset" / "stores.csv"
)

# Use the cleaned IST timestamp column.
timestamp_col = (
    "created_at_ist"
    if "created_at_ist" in orders.columns
    else "created_at"
)

orders[timestamp_col] = pd.to_datetime(
    orders[timestamp_col],
    errors="coerce"
)

LAUNCH_DATE = pd.Timestamp("2026-09-28").date()

orders["order_date"] = orders[timestamp_col].dt.date
orders["order_hour"] = orders[timestamp_col].dt.hour

# Keep orders from the service launch onwards.
post_launch = orders[
    orders["order_date"] >= LAUNCH_DATE
].copy()

# Night = 00:00 to before 04:00 IST.
night_orders = post_launch[
    post_launch["order_hour"].between(0, 3)
].copy()

stores["night_enabled"] = (
    stores["night_enabled"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map({"true": True, "false": False})
)

night_stores = stores[
    stores["night_enabled"] == True
].copy()

print("\n========== NIGHT SERVICE SETUP ==========")

print("\nTimestamp column used:", timestamp_col)
print("Delivered orders in all weeks:", len(orders))
print("First order date:", orders["order_date"].min())
print("Last order date:", orders["order_date"].max())

print("\nPost-launch delivered orders:", len(post_launch))
print("Post-launch night orders:", len(night_orders))

print("\nTotal stores:", len(stores))
print("Night-enabled stores:", len(night_stores))

print("\nNight-enabled stores by city:")
print(
    night_stores.groupby("city")["store_id"]
    .nunique()
    .sort_index()
)

# Build every night-enabled store × every service night.
last_date = post_launch["order_date"].max()

service_nights = pd.date_range(
    start=LAUNCH_DATE,
    end=last_date,
    freq="D"
).date

store_nights = pd.MultiIndex.from_product(
    [night_stores["store_id"], service_nights],
    names=["store_id", "order_date"]
).to_frame(index=False)

# Count night orders for each store and date.
night_order_counts = (
    night_orders
    .groupby(["store_id", "order_date"])
    .size()
    .reset_index(name="night_order_count")
)

store_nights = store_nights.merge(
    night_order_counts,
    on=["store_id", "order_date"],
    how="left"
)

store_nights["night_order_count"] = (
    store_nights["night_order_count"].fillna(0).astype(int)
)

print("\n========== STORE-NIGHT COST CHECK ==========")
print("Number of service nights:", len(service_nights))
print("Total store-nights:", len(store_nights))
print(
    "Store-nights with zero orders:",
    (store_nights["night_order_count"] == 0).sum()
)
print(
    "Store-nights with orders:",
    (store_nights["night_order_count"] > 0).sum()
)

print(
    "Total fixed night-store cost (INR):",
    len(store_nights) * 2300
)

print("\nNight orders at non-night-enabled stores:")
non_night_store_ids = set(
    stores.loc[stores["night_enabled"] == False, "store_id"]
)

print(
    night_orders["store_id"]
    .isin(non_night_store_ids)
    .sum()
)

print("\n========== INSPECTION COMPLETE ==========")
