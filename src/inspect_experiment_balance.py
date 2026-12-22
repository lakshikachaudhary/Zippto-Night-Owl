
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "dataset"

customers = pd.read_csv(RAW / "customers.csv")
assignments = pd.read_csv(RAW / "experiment_assignment.csv")

# Combine customer information with experiment assignment.
df = customers.merge(
    assignments,
    on="customer_id",
    how="inner",
    validate="one_to_one"
)

print("\n========== EXPERIMENT BALANCE CHECK ==========")

print("\nTotal assigned customers:", len(df))
print("Unique customers:", df["customer_id"].nunique())

# 1. Check city distribution.
city_counts = pd.crosstab(
    df["city"],
    df["experiment_group"]
)

city_percentages = pd.crosstab(
    df["city"],
    df["experiment_group"],
    normalize="columns"
) * 100

print("\n--- CUSTOMER COUNTS BY CITY ---")
print(city_counts)

print("\n--- CITY DISTRIBUTION WITHIN EACH GROUP (%) ---")
print(city_percentages.round(2))

# 2. Check signup month distribution.
df["signup_month"] = pd.to_datetime(
    df["signup_date"]
).dt.to_period("M").astype(str)

signup_counts = pd.crosstab(
    df["signup_month"],
    df["experiment_group"]
)

signup_percentages = pd.crosstab(
    df["signup_month"],
    df["experiment_group"],
    normalize="columns"
) * 100

print("\n--- CUSTOMER COUNTS BY SIGNUP MONTH ---")
print(signup_counts)

print("\n--- SIGNUP MONTH DISTRIBUTION WITHIN EACH GROUP (%) ---")
print(signup_percentages.round(2))

# 3. Check whether all customers were assigned exactly once.
print("\n--- DATA VALIDATION ---")
print("Missing experiment groups:", df["experiment_group"].isna().sum())
print("Missing cities:", df["city"].isna().sum())
print("Missing signup dates:", df["signup_date"].isna().sum())

print("\n========== BALANCE CHECK COMPLETED ==========")
