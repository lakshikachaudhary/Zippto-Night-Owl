# Zippto Night Owl — Night Delivery Business Analysis

## Project Overview

Zippto Night Owl is a data analytics project that evaluates the business performance of a grocery delivery service operating during the night (12:00 AM–4:00 AM IST).

The analysis uses 16 weeks of order data to assess data quality, night delivery demand, city-level profitability, unit economics, and the impact of a free-delivery experiment.

## Business Objectives

- Evaluate night delivery demand compared with daytime demand.
- Measure revenue, refunds, delivery costs, and contribution margin.
- Identify cities where night operations are financially challenging.
- Evaluate the effect of free delivery on customer behaviour and profitability.
- Present business findings through an interactive dashboard.

## Tools and Technologies

- Python
- Pandas
- DuckDB and SQL
- Streamlit
- Plotly
- SciPy and Statsmodels
- Git and GitHub

## Analysis Workflow

1. Data inspection and quality assessment.
2. City standardisation and timestamp conversion to IST.
3. Duplicate handling and exclusion of test orders.
4. Unit economics calculation, including rider, packaging, and night store costs.
5. SQL-based analysis of the 12 business questions.
6. Experiment analysis comparing free-delivery and control groups.
7. Interactive dashboard development.
8. Business recommendations and AI-usage assessment.

## Key Findings

- **Night order share:** 16.89% of delivered orders since launch.
- **Night contribution margin:** -₹21.52 per order.
- **Day contribution margin:** ₹97.17 per order.
- **Lowest night contribution margin by city:** Hyderabad at -₹52.14 per order.
- **Free-delivery experiment:** 14.86% higher night orders per assigned customer than the control group.
- **Profitability concern:** The free-delivery group had ₹19.17 lower contribution margin per assigned customer than the control group.

These results indicate that increased night order frequency does not automatically translate into improved profitability.

## Project Structure

```text
Zippto_Night_Owl/
│
├── dashboard/
│   ├── app.py
│   ├── data_loader.py
│
├── reports/
│   ├── AI_Judgment.md
│   └── CFO_Decision_Memo.md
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
├── data/
│   ├── raw/
│   └── processed/
│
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

Place the competition-provided dataset in the expected `data/raw/dataset/` directory, subject to the competition's data-sharing rules.

### 5. Run the analysis scripts

Run the scripts in the appropriate workflow order, beginning with data inspection and cleaning, followed by unit economics, business-question analysis, and experiment analysis.

### 6. Launch the dashboard

```powershell
streamlit run dashboard/app.py
```

## Reports

- `reports/CFO_Decision_Memo.md` — Business recommendation and supporting evidence.
- `reports/AI_Judgment.md` — Documentation of AI assistance, verification, and limitations.

## Data and Reproducibility

The raw and processed datasets are excluded from this repository because redistribution permissions have not yet been confirmed. The analysis requires the original competition dataset to be placed in the expected local directory.

## Limitations

- The analysis covers the available observation period and does not establish long-term profitability.
- Experiment results are interpreted using statistical tests and confidence intervals.
- Weekly changes are descriptive and should not be treated as proof of a novelty effect.
- Contribution margin depends on the cost assumptions provided with the dataset.

## Author

Lakshika Chaudhary