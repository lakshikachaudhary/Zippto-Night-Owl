
from pathlib import Path

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

ECONOMICS_FILE = (
    PROJECT_ROOT / "data" / "processed" / "orders_with_economics.parquet"
)

ASSIGNMENT_FILE = (
    PROJECT_ROOT / "data" / "raw" / "dataset" / "experiment_assignment.csv"
)

LAUNCH_DATE = pd.Timestamp("2026-09-28")


def load_dashboard_data():

    # 1. Load the processed delivered-order data
    orders = pd.read_parquet(ECONOMICS_FILE)

    # 2. Load experiment assignments
    assignments = pd.read_csv(ASSIGNMENT_FILE)

    # 3. Convert order_date into a proper datetime column
    orders["order_date"] = pd.to_datetime(orders["order_date"])

    # 4. Check that every customer has only one experiment assignment
    if assignments["customer_id"].duplicated().any():
        raise ValueError("Duplicate customer IDs found in experiment assignments.")

    # 5. Attach experiment group to each order
    data = orders.merge(
        assignments[["customer_id", "experiment_group"]],
        on="customer_id",
        how="left",
        validate="many_to_one"
    )

    # 6. Check for orders without an experiment group
    unmatched = data["experiment_group"].isna().sum()

    if unmatched > 0:
        raise ValueError(
            f"{unmatched} orders could not be matched to experiment assignments."
        )

    # 7. Calculate week number from the service launch date
    days_since_launch = (data["order_date"] - LAUNCH_DATE).dt.days

    data["week_number"] = (days_since_launch // 7) + 1

    # 8. Create readable week labels for dashboard filters
    data["week_start"] = (
        LAUNCH_DATE
        + pd.to_timedelta((data["week_number"] - 1) * 7, unit="D")
    )

    data["week_end"] = data["week_start"] + pd.Timedelta(days=6)

    data["week_label"] = (
        "Week "
        + data["week_number"].astype(str)
        + " ("
        + data["week_start"].dt.strftime("%d %b")
        + " - "
        + data["week_end"].dt.strftime("%d %b")
        + ")"
    )

    return data


# Run a basic validation when this file is executed directly
if __name__ == "__main__":

    df = load_dashboard_data()

    print("\n========== DASHBOARD DATA CHECK ==========")

    print("\nTotal delivered orders:", len(df))

    print("\nExperiment group counts:")
    print(df["experiment_group"].value_counts())

    print("\nCity counts:")
    print(df["city"].value_counts())

    print("\nPeriod counts:")
    print(df["period"].value_counts())

    print("\nWeek counts:")
    print(
        df.groupby(["week_number", "week_label"])
        .size()
        .to_string()
    )

    print("\nUnmatched experiment assignments:")
    print(df["experiment_group"].isna().sum())

    print("\nDashboard data preparation completed successfully.")
