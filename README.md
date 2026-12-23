
# Zippto Night Owl — Night Delivery Business Analysis

## Project Overview

Zippto Night Owl is a data analytics project that evaluates the business performance of a grocery delivery service operating during the night (12:00 AM–4:00 AM IST).

The source dataset covers 16 weeks of order history. Night-service analysis focuses on the eight-week post-launch period from 28 September to 22 November 2026, assessing demand, city-level profitability, unit economics, and the impact of a free-delivery experiment.

## Business Objectives

- Evaluate night delivery demand compared with daytime demand.
- Measure revenue, refunds, delivery costs, and contribution margin.
- Identify cities where night operations are financially challenging.
- Evaluate the effect of free delivery on customer behaviour and profitability.
- Present business findings through an interactive dashboard.

## Tools and Technologies

- Python
- Pandas and NumPy
- DuckDB and SQL
- Streamlit and Plotly
- SciPy and Statsmodels
- PyArrow
- Git and GitHub

## Analysis Workflow

1. Inspect the source datasets and assess data quality.
2. Standardise city names and convert timestamps to IST.
3. Identify and remove duplicate orders and exclude test orders.
4. Separate delivered orders, refunds, and cancelled orders.
5. Calculate unit economics, including rider, packaging, and night store costs.
6. Answer the 12 business questions using SQL and DuckDB.
7. Analyse the free-delivery experiment using customer-level metrics, statistical tests, and bootstrap confidence intervals.
8. Develop an interactive dashboard.
9. Prepare business recommendations and document AI assistance and verification.

## Key Findings

- **Night order share:** 16.89% of delivered orders since launch.
- **Night contribution margin:** -₹21.52 per order.
- **Day contribution margin:** ₹97.17 per order.
- **Lowest night contribution margin by city:** Hyderabad at -₹52.14 per order.
- **Free-delivery experiment:** 14.86% more night orders per assigned user than the control group.
- **Profitability concern:** The free-delivery group had ₹19.17 lower contribution margin per assigned user than the control group.

The experiment showed a statistically significant increase in night order frequency, but the conversion-rate difference was not statistically significant. Increased order frequency did not translate into improved contribution profitability.

## Project Structure

```text
Zippto_Night_Owl/
├── dashboard/
│   ├── app.py
│   └── data_loader.py
├── reports/
│   ├── AI_Judgment.md
│   ├── Business_Questions_Answers.md
│   ├── CFO_Decision_Memo.md
│   ├── Data_Quality_Report.md
│   ├── Experiment_Analysis_Report.md
│   └── Unit_Economics_Report.md
├── sql/
│   └── business_questions.sql
├── src/
│   ├── inspect_data.py
│   ├── inspect_quality.py
│   ├── inspect_dimensions.py
│   ├── inspect_conflict_columns.py
│   ├── inspect_experiment_balance.py
│   ├── verify_duplicates.py
│   ├── verify_duplicate_groups.py
│   ├── verify_refunds.py
│   ├── verify_unmatched.py
│   ├── inspect_night_setup.py
│   ├── clean_data.py
│   ├── analyze_unit_economics.py
│   ├── answer_business_questions.py
│   └── experiment_analysis.py
├── data/
│   ├── raw/
│   └── processed/
├── requirements.txt
└── README.md
```

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/lakshikachaudhary/Zippto-Night-Owl.git
cd Zippto-Night-Owl
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Add the dataset

Place the competition-provided dataset in:

```text
data/raw/dataset/
```

The raw and processed datasets are not included in this repository. Use the original competition-provided files and follow the competition's data-sharing rules.

### 5. Run the analysis

From the project root, execute the main scripts in this order:

```powershell
python .\src\inspect_data.py
python .\src\clean_data.py
python .\src\analyze_unit_economics.py
python .\src\answer_business_questions.py
python .\src\experiment_analysis.py
```

The cleaning and analysis scripts generate intermediate files under `data/processed/` and SQL output under `sql/`.

### 6. Launch the dashboard

```powershell
streamlit run dashboard/app.py
```

## Reports

The reports document the methodology, findings, statistical analysis, and business recommendations.

- [Data Quality Report](reports/Data_Quality_Report.md) — Data issues, cleaning decisions, and validation.
- [Unit Economics Report](reports/Unit_Economics_Report.md) — Revenue, costs, and contribution margin analysis.
- [Business Questions and Answers](reports/Business_Questions_Answers.md) — Answers to all 12 business questions.
- [Experiment Analysis Report](reports/Experiment_Analysis_Report.md) — Free-delivery experiment, statistical tests, and confidence intervals.
- [CFO Decision Memo](reports/CFO_Decision_Memo.md) — Business recommendations and decision rationale.
- [AI Judgment](reports/AI_Judgment.md) — AI assistance, verification steps, and limitations.

## Data and Reproducibility

The raw and processed datasets are excluded from this repository because redistribution permissions have not been confirmed.

The analysis requires the original competition dataset to be placed in the expected local directory before execution.

## Limitations

- The analysis covers the available observation period and does not establish long-term profitability.
- Experiment results are interpreted using statistical tests and confidence intervals.
- Weekly changes are descriptive and should not be treated as proof of a novelty effect.
- Contribution margin depends on the cost assumptions provided with the competition dataset.
- The analysis reflects the available data and does not establish causal explanations for every observed business outcome.

## Author

Lakshika Chaudhary
