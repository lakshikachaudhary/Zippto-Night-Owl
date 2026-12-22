# AI Judgment and Validation — Zippto Night Owl

## 1. Where AI helped

AI was used as a development and learning assistant during the project.

- Helped explain Python, Pandas, DuckDB SQL queries and statistical concepts.
- Assisted in structuring the data-cleaning and unit-economics workflow.
- Helped debug Python errors and improve code readability.
- Assisted with Streamlit dashboard layout and presentation.
- Helped interpret experiment results and organise business findings.

AI-generated suggestions were treated as suggestions, not as verified results.

## 2. How I checked AI-assisted work

I validated the work using independent checks:

- Compared raw and cleaned row counts to verify duplicate removal and test-order exclusion.
- Checked repeated order IDs after normalising city names and converting timestamps to IST.
- Verified that all 10,005 refund records linked to delivered orders.
- Checked experiment assignment joins and confirmed that all 29,343 post-launch night orders matched assigned customers.
- Reconciled the allocated night-store cost of ₹20,60,800 against 896 store-nights at ₹2,300 each.
- Compared Q6 and Q7 SQL results with the previously generated unit-economics summaries.
- Tested dashboard filters and CSV exports against known analysis totals.
- Used confidence intervals and statistical tests to distinguish significant experiment results from differences that could be due to sampling variation.

## 3. One instance where AI was wrong

During dashboard development, an AI-assisted filtering suggestion used scalar Boolean values in a Pandas filtering expression instead of Boolean Series aligned with the dataframe index.

This caused a `KeyError: True` when the dashboard filters were applied.

I checked the error, identified the incorrect filtering logic, and corrected it by using `pd.Series(True, index=df.index)` for unselected filters.

This experience reinforced that AI-generated code must be executed, tested and understood before being accepted.

## 4. Overall judgment

AI improved development speed and helped me understand unfamiliar tools. However, I retained responsibility for the cleaning decisions, calculations, validation, interpretation and final business recommendations.

The final results were accepted only after checking them against the source data, independent calculations, SQL outputs and dashboard tests.