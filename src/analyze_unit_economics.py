
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# Load cleaned delivered orders and store information.
orders = pd.read_parquet(
    ROOT / "data" / "processed" / "delivered_orders.parquet"
)

stores = pd.read_csv(
    ROOT / "data" / "raw" / "dataset" / "stores.csv"
)

# Convert timestamps and retain the period from launch onwards.
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"],
    errors="coerce"
)

LAUNCH_DATE = pd.Timestamp("2026-09-28").date()

orders["order_date"] = orders["created_at_ist"].dt.date
orders["hour"] = orders["created_at_ist"].dt.hour

orders = orders[
    orders["order_date"] >= LAUNCH_DATE
].copy()

# Cost assumptions from cost_sheet.json.
GROSS_MARGIN_RATE = 0.22
PACKAGING_COST = 7.0
NIGHT_STORE_COST = 2300.0

# Rider cost by IST hour, from cost_rider_by_hour.csv.
rider_costs = pd.read_csv(
    ROOT / "data" / "raw" / "dataset" / "cost_rider_by_hour.csv"
)

rider_cost_map = dict(
    zip(
        rider_costs["hour"],
        rider_costs["rider_cost_per_order"]
    )
)

orders["rider_cost"] = orders["hour"].map(rider_cost_map)

if orders["rider_cost"].isna().any():
    raise ValueError("Some orders do not have a matching rider cost.")

# Define night and day.
orders["period"] = orders["hour"].apply(
    lambda hour: "Night" if 0 <= hour < 4 else "Day"
)

# Define six descriptive hour bands.
def assign_hour_band(hour):
    if 0 <= hour <= 3:
        return "Night (00-03)"
    elif 4 <= hour <= 7:
        return "Early morning (04-07)"
    elif 8 <= hour <= 11:
        return "Morning (08-11)"
    elif 12 <= hour <= 15:
        return "Afternoon (12-15)"
    elif 16 <= hour <= 19:
        return "Evening (16-19)"
    else:
        return "Late evening (20-23)"


orders["hour_band"] = orders["hour"].apply(assign_hour_band)

# Calculate net revenue and order-level variable costs.
orders["net_revenue"] = (
    GROSS_MARGIN_RATE * (orders["gmv"] - orders["discount"])
    + orders["delivery_fee"]
)

orders["packaging_cost"] = PACKAGING_COST

orders["variable_cost"] = (
    orders["rider_cost"] + orders["packaging_cost"]
)

orders["contribution_before_store_cost"] = (
    orders["net_revenue"] - orders["variable_cost"]
)

# Calculate the number of night orders per store per night.
night_orders = orders[
    orders["period"] == "Night"
].copy()

store_night_counts = (
    night_orders
    .groupby(["store_id", "order_date"])
    .size()
    .reset_index(name="orders_in_store_night")
)

# Every enabled store-night incurs the fixed cost.
# The full store-night cost is spread across that store-night's orders.
store_night_counts["fixed_cost_per_order"] = (
    NIGHT_STORE_COST / store_night_counts["orders_in_store_night"]
)

orders = orders.merge(
    store_night_counts[
        ["store_id", "order_date", "fixed_cost_per_order"]
    ],
    on=["store_id", "order_date"],
    how="left"
)

orders["fixed_cost_per_order"] = (
    orders["fixed_cost_per_order"].fillna(0)
)

# Fixed night-store costs apply only to night orders.
orders.loc[
    orders["period"] != "Night",
    "fixed_cost_per_order"
] = 0

orders["allocated_store_cost"] = (
    orders["fixed_cost_per_order"]
)

orders["contribution_after_store_cost"] = (
    orders["contribution_before_store_cost"]
    - orders["allocated_store_cost"]
)

# Add a store-level validation.
orders = orders.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left",
    validate="many_to_one"
)

if orders["night_enabled"].isna().any():
    raise ValueError("Some orders could not be matched to a store.")

if (
    (orders["period"] == "Night")
    & (~orders["night_enabled"])
).any():
    raise ValueError("Night orders found at non-night-enabled stores.")

# Refresh night_orders after all cost columns have been added.
night_orders = orders[
    orders["period"] == "Night"
].copy()

# Summary function.
def summarize(data, group_columns):
    result = (
        data.groupby(group_columns, dropna=False)
        .agg(
            orders=("order_id", "count"),
            gmv=("gmv", "sum"),
            discounts=("discount", "sum"),
            delivery_fees=("delivery_fee", "sum"),
            net_revenue=("net_revenue", "sum"),
            rider_cost=("rider_cost", "sum"),
            packaging_cost=("packaging_cost", "sum"),
            store_fixed_cost=("allocated_store_cost", "sum"),
            contribution_before_store_cost=(
                "contribution_before_store_cost", "sum"
            ),
            contribution_after_store_cost=(
                "contribution_after_store_cost", "sum"
            )
        )
        .reset_index()
    )

    result["margin_per_order"] = (
        result["contribution_after_store_cost"] / result["orders"]
    )

    return result


print("\n========== UNIT ECONOMICS ==========")

print("\nPost-launch delivered orders:", len(orders))
print("Night orders:", (orders["period"] == "Night").sum())
print("Day orders:", (orders["period"] == "Day").sum())

print("\n========== CITY AND HOUR-BAND ECONOMICS ==========")

by_city_hour = summarize(
    orders,
    ["city", "hour_band"]
)

print(
    by_city_hour.round(2).to_string(index=False)
)

print("\n========== NIGHT VS DAY ECONOMICS ==========")

by_period = summarize(
    orders,
    ["period"]
)

print(
    by_period.round(2).to_string(index=False)
)

print("\n========== NIGHT ECONOMICS BY CITY ==========")

night_by_city = summarize(
    night_orders,
    ["city"]
).sort_values("margin_per_order")

print(
    night_by_city.round(2).to_string(index=False)
)

print("\n========== VALIDATION ==========")

print(
    "Total allocated night store cost:",
    round(orders["allocated_store_cost"].sum(), 2)
)

print(
    "Expected fixed night store cost:",
    896 * NIGHT_STORE_COST
)

print(
    "Difference:",
    round(
        orders["allocated_store_cost"].sum()
        - (896 * NIGHT_STORE_COST),
        2
    )
)

print(
    "\nNight orders with missing fixed-cost allocation:",
    night_orders["order_id"].isin(
        orders.loc[
            (orders["period"] == "Night")
            & (orders["allocated_store_cost"] == 0),
            "order_id"
        ]
    ).sum()
)

print("\n========== ANALYSIS COMPLETE ==========")


# ==========================================
# SAVE ANALYSIS OUTPUTS
# ==========================================

# Save enriched order-level data.
orders.to_parquet(
    ROOT / "data" / "processed" / "orders_with_economics.parquet",
    index=False
)

# Save summary tables.
by_city_hour.to_csv(
    ROOT / "data" / "processed" / "economics_city_hour.csv",
    index=False
)

by_period.to_csv(
    ROOT / "data" / "processed" / "economics_day_night.csv",
    index=False
)

night_by_city.to_csv(
    ROOT / "data" / "processed" / "economics_night_city.csv",
    index=False
)

print("\nSaved enriched orders and economics summary files.")


# Save enriched order-level data for later analysis and dashboard use.
orders.to_parquet(
    ROOT / "data" / "processed" / "orders_with_economics.parquet",
    index=False
)

# Save summary tables.
by_city_hour.to_csv(
    ROOT / "data" / "processed" / "economics_city_hour.csv",
    index=False
)

by_period.to_csv(
    ROOT / "data" / "processed" / "economics_day_night.csv",
    index=False
)

night_by_city.to_csv(
    ROOT / "data" / "processed" / "economics_night_city.csv",
    index=False
)

print("\nSaved enriched orders and economics summary files.")
