from pathlib import Path

import pandas as pd

from data_loader import load_dashboard_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "dashboard" / "public_dashboard_summary.csv"


def main():

    df = load_dashboard_data().copy()

    # Calculate on-time status before aggregation.
    df["on_time_order"] = (
        df["delivered_minutes"] <= df["promised_minutes"]
    ).astype(int)

    # Aggregate at the dashboard filter dimensions.
    summary = (
        df.groupby(
            [
                "city",
                "hour_band",
                "week_number",
                "week_label",
                "period",
                "experiment_group",
            ],
            as_index=False,
            observed=True,
        )
        .agg(
            orders=("order_id", "size"),
            total_gmv=("gmv", "sum"),
            total_contribution=(
                "contribution_after_store_cost",
                "sum",
            ),
            on_time_orders=("on_time_order", "sum"),
        )
    )

    # Privacy safeguard: do not publish small groups.
    if (summary["orders"] < 20).any():
        raise ValueError(
            "A group contains fewer than 20 orders. "
            "Public summary was not created."
        )

    # Save only aggregated business metrics.
    summary.to_csv(OUTPUT_FILE, index=False)

    print("Public summary created:", OUTPUT_FILE)
    print("Aggregated groups:", len(summary))
    print("Total orders:", summary["orders"].sum())
    print("Smallest group:", summary["orders"].min())
    print("Columns:", summary.columns.tolist())


if __name__ == "__main__":
    main()
