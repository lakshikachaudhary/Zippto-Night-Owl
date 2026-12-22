# Zippto Night Owl — Experiment Analysis Report

## 1. Objective

The objective of this experiment is to evaluate whether offering free delivery influences night-service customer behaviour and business performance.

Customers were assigned to two groups:

- **Free-delivery group:** Customers assigned to the free-delivery treatment.
- **Control group:** Customers assigned to the control condition.

The analysis includes night-order conversion, order frequency, average order value (AOV), contribution margin, statistical significance, confidence intervals, and weekly trends.

The experiment analysis includes all 42,000 assigned customers, including customers who placed no night orders.

## 2. Experiment Group Overview

| Metric | Control | Free delivery |
|---|---:|---:|
| Assigned users | 20,902 | 21,098 |
| Night purchasers | 4,426 | 4,542 |
| Night conversion | 21.18% | 21.53% |
| Night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Average order value | ₹474.54 | ₹475.54 |
| Night GMV | ₹64,48,561.05 | ₹74,91,593.21 |
| Contribution per assigned user | −₹5.41 | −₹24.58 |
| Total night contribution | −₹1,12,991.48 | −₹5,18,521.94 |

**Initial observation:** The free-delivery group generated more night orders and higher night GMV. However, its contribution margin was lower.

## 3. Randomisation and Group Balance

The experiment contains 42,000 unique assigned customers:

- Control: 20,902 customers.
- Free delivery: 21,098 customers.

The assignment data was checked for unique customer IDs, missing assignments, and distribution across cities and signup months.

City distribution:

| City | Control | Free delivery |
|---|---:|---:|
| Bengaluru | 7,119 | 7,255 |
| Gurugram | 3,798 | 3,729 |
| Hyderabad | 3,731 | 3,727 |
| Mumbai | 6,254 | 6,387 |

The city and signup-month distributions were broadly similar between the groups. This provides an initial check of observed group balance.

However, similar observed distributions do not prove that every measured or unmeasured customer characteristic is balanced.

## 4. Experiment Metrics and Results

### 4.1 Night conversion rate

Conversion is calculated as:

`Night purchasers / Assigned users`

| Group | Conversion |
|---|---:|
| Control | 21.18% |
| Free delivery | 21.53% |

- Absolute difference: +0.35 percentage points.
- Relative lift: approximately +1.67%.
- 95% confidence interval for the difference: −0.41 to +1.14 percentage points.
- Two-proportion z-test p-value: 0.3773.

**Interpretation:** The free-delivery group had slightly higher conversion, but the difference is not statistically significant. The available evidence does not establish that free delivery increased the probability of a customer purchasing at night.

### 4.2 Night orders per assigned user

This metric includes customers with zero night orders.

`Total night orders / Total assigned users`

| Group | Night orders per assigned user |
|---|---:|
| Control | 0.6501 |
| Free delivery | 0.7467 |

- Absolute difference: +0.0966 orders per assigned user.
- Relative lift: +14.86%.
- 95% confidence interval for the difference: 0.0680 to 0.1249.
- Welch t-test p-value: approximately 1.66 × 10⁻¹⁰.

**Interpretation:** Free delivery is associated with a statistically significant increase in night-order frequency per assigned customer.

This is a frequency result, not a conversion result.

### 4.3 Average order value

| Group | Average night AOV |
|---|---:|
| Control | ₹474.54 |
| Free delivery | ₹475.54 |

- Absolute difference: approximately +₹0.99.
- Relative difference: approximately +0.21%.
- 95% customer-level bootstrap confidence interval: −₹4.17 to +₹6.30.

**Interpretation:** The AOV difference is small, and the confidence interval crosses zero. There is insufficient evidence of a meaningful AOV improvement from free delivery.

No p-value was calculated for this comparison.

### 4.4 Contribution margin per assigned user

| Group | Contribution per assigned user |
|---|---:|
| Control | −₹5.41 |
| Free delivery | −₹24.58 |

- Absolute difference: −₹19.17 per assigned user.
- 95% confidence interval: −₹20.51 to −₹17.89.
- Welch t-test p-value: approximately 4.88 × 10⁻¹⁷⁴.

**Interpretation:** The free-delivery group had a substantially lower contribution margin per assigned customer.

The negative result indicates that the additional night-order activity did not compensate for the associated economics under the current cost assumptions.

The relative percentage change is not used for this comparison because the control-group margin is already negative, making a relative percentage lift misleading.

## 5. Weekly Experiment Trends

Night orders per assigned user were compared between the two groups for each of the eight post-launch weeks.

| Week | Control | Free delivery | Relative lift |
|---|---:|---:|---:|
| 1 | 0.0794 | 0.1084 | +36.57% |
| 2 | 0.0789 | 0.1003 | +27.19% |
| 3 | 0.0851 | 0.0954 | +12.05% |
| 4 | 0.0790 | 0.0904 | +14.42% |
| 5 | 0.0801 | 0.0883 | +10.19% |
| 6 | 0.0815 | 0.0917 | +12.51% |
| 7 | 0.0819 | 0.0880 | +7.47% |
| 8 | 0.0843 | 0.0842 | −0.03% |

**Interpretation:**

The free-delivery group initially showed a larger frequency advantage. The difference generally declined over the eight weeks and was almost zero by Week 8.

This pattern is consistent with a possible novelty or early-adoption effect. However, weekly significance tests were not conducted, and the observed trend alone cannot establish the cause of the decline.

## 6. Statistical Methodology

The experiment analysis was performed using Python, Pandas, SciPy, and statistical methods.

The following methods were used:

| Metric | Statistical method |
|---|---|
| Night conversion | Two-proportion z-test |
| Night orders per assigned user | Welch t-test and bootstrap confidence interval |
| AOV | Customer-level bootstrap confidence interval |
| Contribution margin per assigned user | Welch t-test and bootstrap confidence interval |

The bootstrap comparisons used 2,000 resamples with a fixed random seed of 42.

The assigned-customer dataset includes zero-order customers. This is important because measuring only customers who purchased would exclude non-purchasers and would not correctly represent the experiment's effect across all assigned users.

Welch t-tests provide a comparison of group means without assuming equal variances. Contribution outcomes can be skewed and contain many zero values, so the bootstrap confidence interval is also reported.

Statistical significance does not by itself establish business importance or guarantee that the result will generalise to other periods.

## 7. Business Interpretation

The experiment highlights a trade-off between customer activity and profitability.

1. Free delivery increased night-order frequency per assigned user by 14.86%.
2. Night conversion did not improve significantly.
3. AOV showed no meaningful demonstrated improvement.
4. Contribution margin per assigned user was approximately ₹19.17 lower in the free-delivery group.
5. The weekly frequency advantage declined substantially and approached zero by Week 8.

The increase in order frequency should therefore not be evaluated in isolation. Additional orders are not necessarily beneficial if their contribution economics are negative.

## 8. Recommendation

Based on the observed results, a blanket expansion of free delivery for night service is not recommended at this stage.

The business should:

- Evaluate promotional costs and contribution margin together with order frequency.
- Investigate whether targeted offers can improve profitable repeat behaviour.
- Monitor the weekly effect rather than relying only on early experiment performance.
- Continue city-level profitability analysis to identify where night operations can improve.

Any further promotion should be evaluated using customer-level outcomes and contribution economics, not order volume alone.

## 9. Limitations

- The analysis covers eight post-launch weeks, so longer-term effects remain unknown.
- Similar city and signup-month distributions do not establish balance across all possible customer characteristics.
- Weekly lift trends are descriptive; weekly significance tests were not performed.
- AOV confidence intervals cross zero, so the observed difference should not be treated as a demonstrated improvement.
- The experiment findings depend on the supplied cost assumptions and contribution-margin methodology.
- A statistically significant increase in order frequency does not automatically imply a profitable business outcome.

## 10. Tools and Reproducibility

The analysis uses:

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Bootstrap resampling
- Customer-level experiment analysis

Main analysis script:

`src/experiment_analysis.py`

Generated result files:

- `data/processed/experiment_group_summary.csv`
- `data/processed/experiment_statistical_tests.csv`
- `data/processed/experiment_weekly_lift.csv`
- `data/processed/experiment_weekly_trends.csv`

Run the analysis using:

`python src/experiment_analysis.py`

## 11. Conclusion

Free delivery increased night-order frequency per assigned customer, with a statistically significant relative lift of 14.86%.

However, the experiment did not demonstrate a statistically significant improvement in night conversion or AOV. More importantly, contribution margin per assigned customer was approximately ₹19.17 lower in the free-delivery group.

The results suggest that increasing order frequency through free delivery may come at a substantial profitability cost. The business should prioritise profitable customer activity rather than pursuing higher order volume alone.