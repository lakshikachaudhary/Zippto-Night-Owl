
from pathlib import Path
import duckdb
import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data"
RAW = DATA / "raw" / "dataset"
PROCESSED = DATA / "processed"
SQL_DIR = ROOT / "sql"

SQL_DIR.mkdir(exist_ok=True)

delivered_file = (PROCESSED / "delivered_orders.parquet").as_posix()
refunds_file = (PROCESSED / "refunds.parquet").as_posix()
economics_file = (PROCESSED / "orders_with_economics.parquet").as_posix()
raw_orders_file = (RAW / "orders.csv").as_posix()
assignment_file = (RAW / "experiment_assignment.csv").as_posix()


# --------------------------------------------------
# 2. CONNECT TO DUCKDB AND PREPARE DATA
# --------------------------------------------------

con = duckdb.connect()

con.execute(f"""
    CREATE VIEW delivered AS
    SELECT *
    FROM read_parquet('{delivered_file}')
""")

con.execute(f"""
    CREATE VIEW refunds AS
    SELECT *
    FROM read_parquet('{refunds_file}')
""")

con.execute(f"""
    CREATE VIEW economics AS
    SELECT *
    FROM read_parquet('{economics_file}')
""")

con.execute(f"""
    CREATE VIEW assignments AS
    SELECT *
    FROM read_csv_auto('{assignment_file}')
""")

con.execute(f"""
    CREATE VIEW raw_orders AS
    SELECT *
    FROM read_csv('{raw_orders_file}', all_varchar = true)
""")

# Since-launch delivered orders, with Night/Day classification.
con.execute("""
    CREATE VIEW postlaunch AS
    SELECT *,
        CASE
            WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3
            THEN 'Night'
            ELSE 'Day'
        END AS period
    FROM delivered
    WHERE created_at_ist >=
        TIMESTAMPTZ '2026-09-28 00:00:00+05:30'
""")


# --------------------------------------------------
# 3. BUSINESS QUESTION SQL QUERIES
# --------------------------------------------------

queries = {

    "Q1 - Delivered orders, all 16 weeks": """
        SELECT COUNT(*) AS delivered_orders
        FROM delivered
    """,

    "Q2 - Net GMV by city since launch": """
        WITH refund_totals AS (
            SELECT
                original_order_id,
                SUM(-gmv) AS refunded_gmv
            FROM refunds
            GROUP BY original_order_id
        )
        SELECT
            p.city,
            ROUND(
                SUM(p.gmv) - SUM(COALESCE(r.refunded_gmv, 0)),
                2
            ) AS net_gmv
        FROM postlaunch p
        LEFT JOIN refund_totals r
            ON p.order_id = r.original_order_id
        GROUP BY p.city
        ORDER BY net_gmv DESC
    """,

    "Q3 - Night order share since launch": """
        SELECT
            COUNT(*) FILTER (WHERE period = 'Night')
                AS night_orders,
            COUNT(*) AS total_orders,
            ROUND(
                100.0 *
                COUNT(*) FILTER (WHERE period = 'Night')
                / COUNT(*),
                2
            ) AS night_order_share_pct
        FROM postlaunch
    """,

    "Q4 - Night and day average order value": """
        SELECT
            period,
            COUNT(*) AS orders,
            ROUND(SUM(gmv), 2) AS total_gmv,
            ROUND(AVG(gmv), 2) AS average_order_value
        FROM postlaunch
        GROUP BY period
        ORDER BY period
    """,

    "Q5 - Night and day on-time percentage": """
        SELECT
            period,
            COUNT(*) AS delivered_orders,
            ROUND(
                100.0 * AVG(
                    CASE
                        WHEN delivered_minutes <= promised_minutes
                        THEN 1.0
                        ELSE 0.0
                    END
                ),
                2
            ) AS on_time_pct
        FROM postlaunch
        GROUP BY period
        ORDER BY period
    """,

    "Q6 - Day and night contribution margin per order": """
        SELECT
            period,
            COUNT(*) AS delivered_orders,
            ROUND(SUM(gmv), 2) AS total_gmv,
            ROUND(SUM(net_revenue), 2) AS net_revenue,
            ROUND(SUM(rider_cost), 2) AS rider_cost,
            ROUND(SUM(packaging_cost), 2) AS packaging_cost,
            ROUND(SUM(allocated_store_cost), 2)
                AS allocated_store_cost,
            ROUND(SUM(contribution_after_store_cost), 2)
                AS total_contribution,
            ROUND(AVG(contribution_after_store_cost), 2)
                AS contribution_margin_per_order
        FROM economics
        WHERE created_at_ist >=
            TIMESTAMPTZ '2026-09-28 00:00:00+05:30'
        GROUP BY period
        ORDER BY period
    """,

    "Q7 - Night contribution margin by city": """
        SELECT
            city,
            COUNT(*) AS night_orders,
            ROUND(SUM(net_revenue), 2) AS net_revenue,
            ROUND(SUM(rider_cost), 2) AS rider_cost,
            ROUND(SUM(packaging_cost), 2) AS packaging_cost,
            ROUND(SUM(allocated_store_cost), 2)
                AS allocated_store_cost,
            ROUND(SUM(contribution_after_store_cost), 2)
                AS total_contribution,
            ROUND(AVG(contribution_after_store_cost), 2)
                AS contribution_margin_per_order
        FROM economics
        WHERE period = 'Night'
          AND created_at_ist >=
              TIMESTAMPTZ '2026-09-28 00:00:00+05:30'
        GROUP BY city
        ORDER BY contribution_margin_per_order ASC
    """,

    "Q8 - Night repeat rate": """
        WITH customer_night_orders AS (
            SELECT
                customer_id,
                COUNT(*) AS night_orders
            FROM postlaunch
            WHERE period = 'Night'
            GROUP BY customer_id
        )
        SELECT
            COUNT(*) AS night_customers,
            COUNT(*) FILTER (
                WHERE night_orders >= 2
            ) AS repeat_customers,
            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE night_orders >= 2
                ) / COUNT(*),
                2
            ) AS night_repeat_rate_pct
        FROM customer_night_orders
    """,

    "Q9 - Refund rate for night and day": """
        WITH refund_totals AS (
            SELECT
                original_order_id,
                SUM(-gmv) AS refunded_gmv
            FROM refunds
            GROUP BY original_order_id
        )
        SELECT
            p.period,
            ROUND(SUM(p.gmv), 2) AS total_gmv,
            ROUND(
                SUM(COALESCE(r.refunded_gmv, 0)),
                2
            ) AS refunded_gmv,
            ROUND(
                100.0 *
                SUM(COALESCE(r.refunded_gmv, 0))
                / SUM(p.gmv),
                2
            ) AS refund_rate_pct
        FROM postlaunch p
        LEFT JOIN refund_totals r
            ON p.order_id = r.original_order_id
        GROUP BY p.period
        ORDER BY p.period
    """,

    "Q10 - Duplicate order rows removed": """
        WITH duplicate_counts AS (
            SELECT
                order_id,
                COUNT(*) AS row_count
            FROM raw_orders
            GROUP BY order_id
            HAVING COUNT(*) > 1
        )
        SELECT
            SUM(row_count - 1) AS duplicate_rows_removed
        FROM duplicate_counts
    """,

    "Q11 - Raw UTC-stamped timestamp rows": """
        SELECT
            COUNT(*) AS utc_stamped_rows
        FROM raw_orders
        WHERE regexp_matches(created_at, 'Z$')
    """,

    "Q12 - Night orders per assigned experiment user": """
        SELECT
            a.experiment_group,
            COUNT(p.order_id) AS night_orders,
            COUNT(DISTINCT a.customer_id) AS assigned_users,
            ROUND(
                COUNT(p.order_id) * 1.0
                / COUNT(DISTINCT a.customer_id),
                4
            ) AS night_orders_per_assigned_user
        FROM assignments a
        LEFT JOIN postlaunch p
            ON a.customer_id = p.customer_id
            AND p.period = 'Night'
        GROUP BY a.experiment_group
        ORDER BY a.experiment_group
    """
}


# --------------------------------------------------
# 4. EXECUTE QUERIES AND DISPLAY ANSWERS
# --------------------------------------------------

sql_output = [
    "-- Zippto Night Owl: Business Questions SQL",
    "-- Generated by src/answer_business_questions.py",
    ""
]

results = {}

print("\n========== BUSINESS QUESTIONS ==========\n")

for title, query in queries.items():

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    result = con.execute(query).df()
    results[title] = result

    print(result.to_string(index=False))

    sql_output.append(f"-- {title}")
    sql_output.append(query.strip() + ";")
    sql_output.append("")


# --------------------------------------------------
# 5. CALCULATE EXPERIMENT LIFT
# --------------------------------------------------

experiment = results[
    "Q12 - Night orders per assigned experiment user"
]

rates = dict(zip(
    experiment["experiment_group"],
    experiment["night_orders_per_assigned_user"]
))

free_delivery_rate = rates["free_delivery"]
control_rate = rates["control"]

lift = (
    (free_delivery_rate - control_rate)
    / control_rate
) * 100

print("\n" + "=" * 65)
print("Q12 - EXPERIMENT PERCENTAGE LIFT")
print("=" * 65)

print(f"Free-delivery group: {free_delivery_rate:.4f}")
print(f"Control group:       {control_rate:.4f}")
print(f"Percentage lift:     {lift:.2f}%")

# --------------------------------------------------
# 7. SAVE SQL QUERIES
# --------------------------------------------------

sql_file = SQL_DIR / "business_questions.sql"

sql_file.write_text(
    "\n".join(sql_output),
    encoding="utf-8"
)

print("\nSQL queries saved to:")
print(sql_file)

print("\n========== ANALYSIS COMPLETED ==========")

con.close()
