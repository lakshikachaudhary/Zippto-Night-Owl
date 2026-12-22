# M1 – Data Quality and Cleaning Report

## 1. Objective

The objective of data cleaning was to prepare a reliable order-level dataset for analysing Zippto's 16-week grocery delivery operations. The raw data contained duplicate order records, inconsistent city names, timestamps from different time zones, test orders, and refund records that required separate treatment.

The original raw files were preserved. Cleaning was performed through Python scripts, and the cleaned datasets were saved separately in the `data/processed/` directory.

## 2. Raw dataset overview

The original `orders.csv` contained **340,249 rows and 15 columns**.

| Data source | Raw records |
|---|---:|
| Orders | 340,249 |
| Customers | 42,000 |
| Stores | 28 |
| Riders | 240 |
| Experiment assignments | 42,000 |
| Hourly rider costs | 24 |

The raw order data covered the period from 3 August 2026 onward.

## 3. Data quality issues and corrections

### 3.1 Duplicate order records

- The raw dataset contained **1,133 exact duplicate rows**.
- There were **3,702 order IDs appearing twice**, representing 3,702 extra rows that needed removal.
- Initially, some repeated order IDs appeared to have conflicting fields because city names and timestamps used different formats.
- After normalising city names and converting timestamps to IST, all 3,702 repeated order IDs matched across the compared business fields.
- Each repeated order ID occurred exactly twice.

**Correction:** Duplicate records were removed using `order_id`, retaining one record per unique order ID.

**Important distinction:** The 1,133 raw exact duplicate rows are included within the 3,702 extra rows removed by order ID. They are not additional rows to subtract.

### 3.2 Inconsistent city names

The raw data contained 13 city-name variants representing four actual cities.

| Standard city | Raw variants |
|---|---|
| Bengaluru | Bengaluru, bengaluru, Bangalore, BLR |
| Mumbai | Mumbai, mumbai, Bombay |
| Gurugram | Gurugram, gurugram, Gurgaon |
| Hyderabad | Hyderabad, hyderabad, Hyd |

**Correction:** A consistent city mapping was applied so that all records use the standard names: Bengaluru, Mumbai, Gurugram and Hyderabad.

This also made it possible to compare orders consistently with the store, rider and customer reference tables.

### 3.3 Mixed timestamp formats and time zones

The raw dataset contained two timestamp conventions:

| Source system | Rows | Timestamp format |
|---|---:|---|
| app | 238,025 | No UTC `Z` suffix; local IST timestamps |
| legacy_pos | 102,224 | UTC timestamps ending in `Z` |

This difference mattered because the analysis defines night service as **00:00 to before 04:00 IST**.

**Correction:**
- App timestamps were localised to `Asia/Kolkata`.
- Legacy POS timestamps were converted from UTC to `Asia/Kolkata`.
- A common IST timestamp column was used for time-based analysis.

Repeated orders from both systems were checked after conversion. Their timestamps matched, confirming that the different formats did not represent different order times.

### 3.4 Test orders and unmatched customer records

The raw data contained **917 rows marked as test orders**.

All 917 rows referred to one customer ID that was absent from the customer and experiment-assignment tables. All these unmatched customer records were test orders. No unknown store IDs or rider IDs were found.

Some test order IDs were duplicated. Therefore, after deduplication, the number of unique test orders was **900**, rather than 917.

**Correction:** Test orders were excluded from business analysis after deduplication.

### 3.5 Refund records and negative GMV

The raw data contained negative GMV values for refunded orders.

- Raw negative-GMV records: 10,128.
- All these records had status `REFUNDED`.
- After deduplication, 10,005 refund records remained.
- All 10,005 refund records were successfully linked to their original delivered orders.
- Unmatched refund records: 0.
- Total absolute refund value after deduplication: **₹33,74,553.45**.

**Correction:** Refund records were retained separately rather than treated as normal delivered orders. Refunds were linked to their original delivered orders using the order ID relationship.

For day/night refund analysis, the original delivered order's timestamp was used to classify the order. The refund transaction timestamp was not used to determine whether the original order was a night or day order.

### 3.6 Missing values

Two columns contained missing values in the raw order data:

| Column | Missing rows | Treatment |
|---|---:|---|
| `promo_code` | 280,899 | Retained as null because a promo code is not required for every order |
| `delivered_minutes` | 18,921 | Retained as null for non-delivered orders |

The 18,921 missing delivery-duration values corresponded exactly to:
- 8,793 cancelled records.
- 10,128 refunded records.

Delivered records did not have missing delivery-duration values. Missing delivery times were therefore not filled with artificial values.

### 3.7 Service launch and night-hour definition

The night service launched on **28 September 2026 at 00:00 IST**.

The analysis used:
- Night: 00:00–03:59 IST.
- Day: 04:00–23:59 IST.

Orders before the launch date were excluded from post-launch night-service analysis, but retained in the overall 16-week cleaned delivered-order dataset.

This prevented pre-launch orders from being incorrectly counted as night-service activity.

## 4. Cleaning reconciliation

The following table reconciles the raw order rows with the cleaned business records.

| Cleaning stage | Rows |
|---|---:|
| Original raw order rows | 340,249 |
| Extra rows removed by duplicate `order_id` | 3,702 |
| Rows after deduplication | 336,547 |
| Unique test orders excluded | 900 |
| Non-test records remaining | 335,647 |

The remaining records were separated by order status:

| Final category | Rows |
|---|---:|
| Delivered orders | 316,981 |
| Refund records | 10,005 |
| Cancelled orders | 8,661 |
| **Total** | **335,647** |

The reconciliation is exact:

**316,981 + 10,005 + 8,661 = 335,647**

## 5. Reference table validation

The reference tables were checked for duplicate identifiers and consistency.

| Reference table | Rows | Unique IDs | Duplicate IDs |
|---|---:|---:|---:|
| Customers | 42,000 | 42,000 | 0 |
| Stores | 28 | 28 | 0 |
| Riders | 240 | 240 | 0 |
| Experiment assignments | 42,000 | 42,000 | 0 |

No city mismatches were found between orders and their matched store, rider or customer records.

The 917 unmatched customer order rows were all identified as test orders and excluded from business analysis.

## 6. Final cleaned dataset

After deduplication and test-order exclusion, the cleaned business dataset contained **335,647 records**, including delivered, refunded and cancelled records.

The final delivered-order dataset contained **316,981 orders** and was used as the primary dataset for order-level business analysis.

For the period from the night-service launch through the end of the available data:
- Post-launch delivered orders: **173,726**
- Post-launch night orders: **29,343**
- Night-order share: **16.89%**

The cleaned datasets were saved as Parquet files in `data/processed/`, including:

- `orders_deduplicated.parquet`
- `business_orders.parquet`
- `delivered_orders.parquet`
- `refunds.parquet`
- `cancelled_orders.parquet`

A cleaning audit file, `cleaning_audit.csv`, was also generated.

## 7. Validation and tools used

The cleaning and validation process used Python, Pandas and the following project scripts:

- `src/inspect_data.py`
- `src/inspect_quality.py`
- `src/verify_duplicates.py`
- `src/inspect_conflict_columns.py`
- `src/verify_duplicate_groups.py`
- `src/verify_refunds.py`
- `src/inspect_dimensions.py`
- `src/verify_unmatched.py`
- `src/clean_data.py`

Validation included checking duplicate order IDs, comparing repeated records after normalisation, reconciling row counts, verifying refund-to-order links, checking reference-table identifiers, and confirming timestamp conversion.

## 8. Conclusion

The cleaning process converted inconsistent raw order records into a consistent dataset suitable for business analysis. Duplicate orders were removed, city names were standardised, timestamps were aligned to IST, test orders were excluded, and refunds were separated from delivered orders.

The final row counts reconcile exactly, all retained refund records link to delivered orders, and the cleaned delivered-order dataset contains 316,981 records.

These checks provide the data-quality foundation for the unit economics, business-question analysis, experiment evaluation and dashboard.