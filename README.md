# Zippto Night Owl — Night Delivery Business Analysis

An end-to-end data analytics project investigating the financial performance of a 10-minute grocery delivery service during night hours.

**Live Dashboard:** [Open Zippto Night Owl](https://zippto-night-owl-da-2026-lk.streamlit.app/)

**GitHub Repository:** [Zippto Night Owl](https://github.com/lakshikachaudhary/Zippto-Night-Owl)

---

## Dashboard Preview

Explore the interactive dashboard and its key analytical findings.

### 1. Dashboard Overview

![Zippto Night Owl Dashboard](screenshots/zippto-night-owl-dashboard-overview.png)

### 2. Night Mode Dashboard

![Zippto Night Owl Night Mode](screenshots/zippto-night-owl-night-mode.png)

### 3. City Profitability Ranking

![City Profitability Ranking](screenshots/zippto_city_profitability.png)

### 4. Free Delivery Experiment Analysis

![Free Delivery Experiment Analysis](screenshots/zippto_experiment_analysis.png)

### 5. Weekly Order Trend

![Weekly Order Trend](screenshots/zippto_weekly_trend.png)

---

## Project Overview

Zippto Night Owl evaluates whether operating a grocery delivery service during night hours is financially sustainable compared with daytime operations.

The source dataset covers 16 weeks of order history. Night-service analysis focuses on the eight-week post-launch period from **28 September to 22 November 2026**.

The project examines demand, city-level profitability, contribution margins, operating costs, and the impact of a free-delivery experiment. Findings are presented through an interactive Streamlit dashboard and supporting business reports.

## Business Objectives

- Evaluate night delivery demand compared with daytime demand.
- Measure revenue, refunds, delivery costs, and contribution margins.
- Identify cities where night operations are financially challenging.
- Evaluate the effect of free delivery on customer behaviour and profitability.
- Present business findings through an interactive dashboard.
- Translate analytical findings into actionable business recommendations.

## Tools and Technologies

| Area | Tools |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Database and queries | DuckDB, SQL |
| Statistical analysis | SciPy, Statsmodels |
| Dashboard and visualisation | Streamlit, Plotly |
| Data handling | PyArrow |
| Version control | Git, GitHub |

## Analysis Workflow

1. Inspected source datasets and assessed data quality.
2. Standardised city names and converted timestamps to IST.
3. Identified duplicate orders and excluded test records.
4. Separated delivered orders, refunds, and cancelled orders.
5. Calculated unit economics, including rider, packaging, and night-store costs.
6. Answered 12 business questions using SQL and DuckDB.
7. Analysed the free-delivery experiment using customer-level metrics, statistical tests, and bootstrap confidence intervals.
8. Developed an interactive dashboard with filters, visualisations, and aggregated data exploration.
9. Prepared business recommendations and documented AI assistance, verification, and limitations.

## Key Business Findings

- **Night order share:** 16.89% of delivered orders during the post-launch period.
- **Night contribution per order:** -₹21.52.
- **Day contribution per order:** ₹97.17.
- **Lowest night contribution per order:** Hyderabad at -₹52.14.
- **Free-delivery experiment:** 14.86% higher night-order frequency per assigned user compared with the control group.
- **Contribution impact:** The free-delivery group generated ₹19.17 lower contribution per assigned user than the control group.

The experiment showed a statistically significant increase in night-order frequency. However, the conversion-rate difference was not statistically significant. Increased order frequency did not translate into improved contribution profitability.

**Business recommendation:** Avoid blanket free-delivery expansion and prioritise improving night-service unit economics. Evaluate targeted promotions using customer-level contribution margin.

## Interactive Dashboard

The public Streamlit dashboard provides:

- Overall business performance KPIs.
- Day-versus-night performance comparison.
- Free-delivery experiment results and statistical evidence.
- Weekly order trends.
- City-wise contribution performance.
- Dynamic business insights.
- City profitability ranking.
- Management decision and action plan.
- Aggregated data exploration and CSV download.

The dashboard supports interactive filters for:

- City
- Hour Band
- Week
- Experiment Group

**Privacy:** The public dashboard displays aggregated business data. Individual order and customer records are not exposed.

[Launch the Live Dashboard](https://zippto-night-owl-da-2026-lk.streamlit.app/)



## Project Structure

```text
Zippto_Night_Owl/
│
├── dashboard/
│   ├── app.py
│   ├── data_loader.py
│   ├── public_app.py
│   ├── public_dashboard_summary.csv
│   └── build_public_data.py
│
├── reports/
│   ├── AI_Judgment.md
│   ├── Business_Questions_Answers.md
│   ├── CFO_Decision_Memo.md
│   ├── Data_Quality_Report.md
│   ├── Experiment_Analysis_Report.md
│   ├── Unit_Economics_Report.md
│   └── Zippto_Night_Owl_Submission_Report.pdf
│
├── sql/
│   └── business_questions.sql
│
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
│
├── requirements.txt
├── build_submission_report.py
├── .gitignore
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

### 4. Launch the public dashboard

```powershell
streamlit run .\dashboard\public_app.py
```

The public dashboard uses the aggregated dataset included in the repository and does not require the original customer-level dataset.

### 5. Add the original dataset for full analysis

Place the competition-provided dataset in the expected local directory:

```text
data/raw/dataset/
```

The raw and processed datasets are not included in this repository. Use the original competition-provided files and follow the competition's data-sharing rules.

### 6. Optional: Run data inspection and verification scripts

These scripts help inspect the source data, investigate data quality, and verify cleaning decisions.

```powershell
python .\src\inspect_data.py
python .\src\inspect_quality.py
python .\src\inspect_dimensions.py
python .\src\inspect_conflict_columns.py
python .\src\inspect_experiment_balance.py
python .\src\verify_duplicates.py
python .\src\verify_duplicate_groups.py
python .\src\verify_refunds.py
python .\src\verify_unmatched.py
python .\src\inspect_night_setup.py
```

### 7. Run the main analysis

```powershell
python .\src\clean_data.py
python .\src\analyze_unit_economics.py
python .\src\answer_business_questions.py
python .\src\experiment_analysis.py
```

The cleaning and analysis scripts generate intermediate outputs under `data/processed/` and SQL-related outputs under `sql/`.

## Reports and Documentation

The reports document the methodology, findings, statistical analysis, data quality decisions, and business recommendations.

- [Data Quality Report](reports/Data_Quality_Report.md) — Data issues, cleaning decisions, and validation.
- [Unit Economics Report](reports/Unit_Economics_Report.md) — Revenue, costs, and contribution margin analysis.
- [Business Questions and Answers](reports/Business_Questions_Answers.md) — Answers to all 12 business questions.
- [Experiment Analysis Report](reports/Experiment_Analysis_Report.md) — Free-delivery experiment, statistical tests, and confidence intervals.
- [CFO Decision Memo](reports/CFO_Decision_Memo.md) — Business recommendations and decision rationale.
- [AI Judgment](reports/AI_Judgment.md) — AI assistance, verification steps, and limitations.
- **Submission Report:** `reports/Zippto_Night_Owl_Submission_Report.pdf` — Consolidated project report.

## Data and Reproducibility

Raw and processed datasets are excluded from this repository because redistribution permissions have not been confirmed.

The public dashboard uses aggregated data. Reproducing the full analytical workflow requires the original competition dataset to be placed in the expected local directory.

## Limitations

- The analysis covers the available observation period and does not establish long-term profitability.
- Experiment findings are based on the observed eight-week period.
- Weekly changes are descriptive and should not be treated as proof of a novelty effect.
- A statistically significant increase in order frequency does not necessarily imply improved profitability.
- Contribution margin depends on the cost assumptions provided with the competition dataset.
- The analysis reflects available data and does not establish causal explanations for every observed business outcome.

## Author

**Lakshika Chaudhary**

Data Analytics | Python | SQL | Pandas | Streamlit