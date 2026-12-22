
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from statsmodels.stats.proportion import proportions_ztest


# --------------------------------------------------
# 1. PATHS AND SETTINGS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
RAW = ROOT / "data" / "raw" / "dataset"

OUTPUT = PROCESSED

LAUNCH_DATE = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")

BOOTSTRAP_ITERATIONS = 2000
RANDOM_SEED = 42

rng = np.random.default_rng(RANDOM_SEED)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

assignments = pd.read_csv(
    RAW / "experiment_assignment.csv"
)

economics = pd.read_parquet(
    PROCESSED / "orders_with_economics.parquet"
)

print("\n========== EXPERIMENT ANALYSIS ==========")

print("\nAssigned customers:", len(assignments))
print("Unique assigned customers:",
      assignments["customer_id"].nunique())


# --------------------------------------------------
# 3. FILTER NIGHT ORDERS
# --------------------------------------------------

night = economics[
    economics["period"] == "Night"
].copy()

night["created_at_ist"] = pd.to_datetime(
    night["created_at_ist"]
)

# Keep orders on or after the launch date.
night = night[
    night["created_at_ist"] >= LAUNCH_DATE
].copy()

print("\nNight delivered orders:", len(night))

# Every night order should have a valid experiment assignment.
night = night.merge(
    assignments[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner",
    validate="many_to_one"
)

print("Night orders matched to experiment groups:", len(night))


# --------------------------------------------------
# 4. BUILD ONE ROW PER ASSIGNED CUSTOMER
# --------------------------------------------------

# Aggregate night outcomes for each customer.
customer_orders = (
    night.groupby("customer_id")
    .agg(
        night_orders=("order_id", "count"),
        night_gmv=("gmv", "sum"),
        night_margin=("contribution_after_store_cost", "sum"),
        average_order_value=("gmv", "mean")
    )
    .reset_index()
)

# Start with every assigned customer.
# Customers without orders will receive zero outcomes.
customer_data = assignments.merge(
    customer_orders,
    on="customer_id",
    how="left",
    validate="one_to_one"
)

numeric_columns = [
    "night_orders",
    "night_gmv",
    "night_margin"
]

customer_data[numeric_columns] = (
    customer_data[numeric_columns].fillna(0)
)

customer_data["night_conversion"] = (
    customer_data["night_orders"] > 0
).astype(int)

# Keep the purchaser-only AOV separate.
# Zero-order customers do not have an AOV.
customer_data["average_order_value"] = (
    customer_data["average_order_value"]
)

print("\nCustomer-level dataset:", len(customer_data))
print(
    "Customers with zero night orders:",
    (customer_data["night_orders"] == 0).sum()
)


# --------------------------------------------------
# 5. HELPER: BOOTSTRAP CONFIDENCE INTERVAL
# --------------------------------------------------

def bootstrap_difference(
    treatment,
    control,
    iterations=BOOTSTRAP_ITERATIONS
):
    """
    Estimate treatment minus control mean difference
    using customer-level bootstrap resampling.
    """

    treatment = np.asarray(treatment, dtype=float)
    control = np.asarray(control, dtype=float)

    differences = np.empty(iterations)

    for i in range(iterations):

        treatment_sample = rng.choice(
            treatment,
            size=len(treatment),
            replace=True
        )

        control_sample = rng.choice(
            control,
            size=len(control),
            replace=True
        )

        differences[i] = (
            treatment_sample.mean()
            - control_sample.mean()
        )

    lower, upper = np.percentile(
        differences,
        [2.5, 97.5]
    )

    return lower, upper


# --------------------------------------------------
# 6. GROUP-LEVEL METRICS
# --------------------------------------------------

summary_rows = []

for group in ["control", "free_delivery"]:

    group_data = customer_data[
        customer_data["experiment_group"] == group
    ].copy()

    assigned_users = len(group_data)

    purchasers = group_data[
        group_data["night_conversion"] == 1
    ]

    summary_rows.append({
        "experiment_group": group,
        "assigned_users": assigned_users,
        "night_purchasers": len(purchasers),

        "night_conversion_pct":
            group_data["night_conversion"].mean() * 100,

        "night_orders":
            group_data["night_orders"].sum(),

        "night_orders_per_assigned_user":
            group_data["night_orders"].mean(),

        "average_order_value":
            night.loc[
                night["experiment_group"] == group,
                "gmv"
            ].mean(),

        "night_gmv":
            group_data["night_gmv"].sum(),

        "margin_per_assigned_user":
            group_data["night_margin"].mean(),

        "total_night_contribution":
            group_data["night_margin"].sum()
    })

group_summary = pd.DataFrame(summary_rows)

print("\n========== GROUP SUMMARY ==========")
print(group_summary.round(4).to_string(index=False))


# --------------------------------------------------
# 7. STATISTICAL TESTS AND CONFIDENCE INTERVALS
# --------------------------------------------------

control = customer_data[
    customer_data["experiment_group"] == "control"
].copy()

treatment = customer_data[
    customer_data["experiment_group"] == "free_delivery"
].copy()


def compare_means(metric_name, column, test_name):

    treatment_values = treatment[column].dropna().to_numpy()
    control_values = control[column].dropna().to_numpy()

    treatment_mean = treatment_values.mean()
    control_mean = control_values.mean()

    difference = treatment_mean - control_mean

    if control_mean != 0:
        lift = difference / abs(control_mean) * 100
    else:
        lift = np.nan

    test = ttest_ind(
        treatment_values,
        control_values,
        equal_var=False
    )

    ci_low, ci_high = bootstrap_difference(
        treatment_values,
        control_values
    )

    return {
        "metric": metric_name,
        "treatment_mean": treatment_mean,
        "control_mean": control_mean,
        "difference": difference,
        "relative_lift_pct": lift,
        "ci_95_lower": ci_low,
        "ci_95_upper": ci_high,
        "p_value": test.pvalue,
        "test": test_name
    }


statistical_results = []

# 1. Night conversion rate.
conversion_table = np.array([
    treatment["night_conversion"].sum(),
    control["night_conversion"].sum()
])

assigned_table = np.array([
    len(treatment),
    len(control)
])

z_stat, conversion_p = proportions_ztest(
    conversion_table,
    assigned_table
)

treatment_conversion = treatment["night_conversion"].mean()
control_conversion = control["night_conversion"].mean()

conversion_difference = (
    treatment_conversion - control_conversion
)

ci_low, ci_high = bootstrap_difference(
    treatment["night_conversion"],
    control["night_conversion"]
)

statistical_results.append({
    "metric": "Night conversion rate",
    "treatment_mean": treatment_conversion,
    "control_mean": control_conversion,
    "difference": conversion_difference,
    "relative_lift_pct":
        conversion_difference / control_conversion * 100,
    "ci_95_lower": ci_low,
    "ci_95_upper": ci_high,
    "p_value": conversion_p,
    "test": "Two-proportion z-test"
})

# 2. Night orders per assigned user.
statistical_results.append(
    compare_means(
        "Night orders per assigned user",
        "night_orders",
        "Welch t-test"
    )
)

# 3. Order-level AOV among customers who placed night orders.
# Estimate total GMV / total orders for each group.
# Bootstrap customers, preserving customer-level clustering.

def bootstrap_aov_difference(
    treatment_data,
    control_data,
    iterations=BOOTSTRAP_ITERATIONS
):
    treatment_gmv = treatment_data["night_gmv"].to_numpy()
    treatment_orders = treatment_data["night_orders"].to_numpy()

    control_gmv = control_data["night_gmv"].to_numpy()
    control_orders = control_data["night_orders"].to_numpy()

    differences = []

    for _ in range(iterations):

        ti = rng.integers(
            0, len(treatment_data), len(treatment_data)
        )
        ci = rng.integers(
            0, len(control_data), len(control_data)
        )

        t_orders = treatment_orders[ti].sum()
        c_orders = control_orders[ci].sum()

        if t_orders == 0 or c_orders == 0:
            continue

        t_aov = treatment_gmv[ti].sum() / t_orders
        c_aov = control_gmv[ci].sum() / c_orders

        differences.append(t_aov - c_aov)

    return np.percentile(differences, [2.5, 97.5])


treatment_aov = (
    treatment["night_gmv"].sum()
    / treatment["night_orders"].sum()
)

control_aov = (
    control["night_gmv"].sum()
    / control["night_orders"].sum()
)

aov_difference = treatment_aov - control_aov

aov_ci_low, aov_ci_high = bootstrap_aov_difference(
    treatment,
    control
)

statistical_results.append({
    "metric": "Order-level average night AOV",
    "treatment_mean": treatment_aov,
    "control_mean": control_aov,
    "difference": aov_difference,
    "relative_lift_pct":
        aov_difference / abs(control_aov) * 100,
    "ci_95_lower": aov_ci_low,
    "ci_95_upper": aov_ci_high,
    "p_value": np.nan,
    "test": "Customer-level bootstrap CI; no p-value"
})


# 4. Contribution margin per assigned user.
statistical_results.append(
    compare_means(
        "Night contribution margin per assigned user",
        "night_margin",
        "Welch t-test"
    )
)

statistical_df = pd.DataFrame(statistical_results)

print("\n========== STATISTICAL COMPARISON ==========")

display_stats = statistical_df.copy()

display_stats["p_value"] = display_stats["p_value"].apply(
    lambda value: (
        "Not calculated"
        if pd.isna(value)
        else "< 0.001"
        if value < 0.001
        else f"{value:.4f}"
    )
)

print(display_stats.round(5).to_string(index=False))

# --------------------------------------------------
# 8. WEEKLY NOVELTY EFFECT ANALYSIS
# --------------------------------------------------

night["week_number"] = (
    (night["created_at_ist"] - LAUNCH_DATE)
    .dt.days // 7 + 1
).astype(int)

weekly_orders = (
    night.groupby(
        ["week_number", "experiment_group"]
    )
    .agg(
        night_orders=("order_id", "count"),
        night_gmv=("gmv", "sum"),
        night_margin=("contribution_after_store_cost", "sum"),
        purchasing_customers=("customer_id", "nunique")
    )
    .reset_index()
)

# Ensure weeks with no orders would still be represented.
all_weeks = sorted(
    range(1, int(
        (night["created_at_ist"].max() - LAUNCH_DATE).days // 7
    ) + 2)
)

all_groups = ["control", "free_delivery"]

complete_index = pd.MultiIndex.from_product(
    [all_weeks, all_groups],
    names=["week_number", "experiment_group"]
)

weekly_orders = (
    weekly_orders.set_index(
        ["week_number", "experiment_group"]
    )
    .reindex(complete_index, fill_value=0)
    .reset_index()
)

weekly_orders["assigned_users"] = (
    weekly_orders["experiment_group"].map(
        assignments["experiment_group"].value_counts()
    )
)

weekly_orders["orders_per_assigned_user"] = (
    weekly_orders["night_orders"]
    / weekly_orders["assigned_users"]
)

weekly_orders["conversion_pct"] = (
    weekly_orders["purchasing_customers"]
    / weekly_orders["assigned_users"] * 100
)

weekly_pivot = weekly_orders.pivot(
    index="week_number",
    columns="experiment_group",
    values="orders_per_assigned_user"
)

weekly_pivot["absolute_difference"] = (
    weekly_pivot["free_delivery"]
    - weekly_pivot["control"]
)

weekly_pivot["relative_lift_pct"] = (
    weekly_pivot["absolute_difference"]
    / weekly_pivot["control"] * 100
)

print("\n========== WEEKLY EXPERIMENT TRENDS ==========")
print(weekly_pivot.round(4).to_string())


# --------------------------------------------------
# 9. SAVE OUTPUT FILES
# --------------------------------------------------

group_summary.to_csv(
    OUTPUT / "experiment_group_summary.csv",
    index=False
)

statistical_df.to_csv(
    OUTPUT / "experiment_statistical_tests.csv",
    index=False
)

weekly_orders.to_csv(
    OUTPUT / "experiment_weekly_trends.csv",
    index=False
)

weekly_pivot.to_csv(
    OUTPUT / "experiment_weekly_lift.csv"
)

print("\n========== FILES SAVED ==========")

print(OUTPUT / "experiment_group_summary.csv")
print(OUTPUT / "experiment_statistical_tests.csv")
print(OUTPUT / "experiment_weekly_trends.csv")
print(OUTPUT / "experiment_weekly_lift.csv")

print("\n========== EXPERIMENT ANALYSIS COMPLETED ==========")
