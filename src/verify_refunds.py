
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

delivered = pd.read_parquet(
    DATA_DIR / "delivered_orders.parquet"
)

refunds = pd.read_parquet(
    DATA_DIR / "refunds.parquet"
)

# Remove the -R suffix to obtain the original order ID.
refunds["original_order_id"] = (
    refunds["order_id"]
    .str.replace(r"-R$", "", regex=True)
)

# Check whether each refund refers to a delivered order.
matched = refunds["original_order_id"].isin(
    delivered["order_id"]
)

print("\n========== REFUND VERIFICATION ==========\n")

print("Refund records:", len(refunds))
print("Unique refund order IDs:", refunds["order_id"].nunique())

print("Refunds linked to delivered orders:", matched.sum())
print("Refunds without a delivered-order match:", (~matched).sum())

print("\nRefund GMV:")
print("Total negative GMV:", round(refunds["gmv"].sum(), 2))
print("Total refund value:", round(-refunds["gmv"].sum(), 2))

print("\nRefund status counts:")
print(refunds["status"].value_counts().to_string())

print("\nRefund date range:")
print("First:", refunds["created_at_ist"].min())
print("Last:", refunds["created_at_ist"].max())

print("\n========== VERIFICATION COMPLETE ==========\n")
