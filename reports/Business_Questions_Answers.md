# Zippto Night Owl — Business Questions and Answers

## 1. Objective

This report answers the 12 business questions provided for the Zippto Night Owl analysis. It uses the cleaned order data, refund records, unit economics calculations, and experiment assignments.

The analysis covers all 16 weeks for the overall delivered-order count. Unless otherwise stated, city, day/night, refund, and experiment performance analyses are restricted to the night-service period beginning **28 September 2026**.

Night is defined as 00:00–03:59 IST. All other hours are classified as Day.

## 2. Summary of Business Answers

| No. | Business question | Answer |
|---|---|---|
| Q1 | How many delivered orders are there after cleaning? | 316,981 |
| Q2 | Which city has the highest net GMV since launch? | Bengaluru — ₹3,21,23,771.74 |
| Q3 | What share of post-launch orders are night orders? | 16.89% |
| Q4 | What is the Day vs Night AOV? | Day ₹575.30; Night ₹475.08 |
| Q5 | What is the Day vs Night on-time delivery rate? | Day 66.58%; Night 80.31% |
| Q6 | What is contribution margin per order? | Day +₹97.17; Night −₹21.52 |
| Q7 | Which city has the worst night contribution margin per order? | Hyderabad — −₹52.14 |
| Q8 | What is the night repeat-customer rate? | 85.72% |
| Q9 | What is the Day vs Night refund rate? | Day 1.81%; Night 2.72% |
| Q10 | How many duplicate order rows were removed? | 3,702 |
| Q11 | How many raw rows have UTC-stamped timestamps? | 102,224 |
| Q12 | How does free delivery affect night orders per assigned user? | 14.86% higher than control |

## 3. Detailed Answers and Interpretations

### Q1. How many delivered orders are present after cleaning across all 16 weeks?

**Answer: 316,981 delivered orders.**

The count is based on the cleaned and deduplicated delivered-orders dataset. Test orders and non-delivered records are excluded.

### Q2. What is the net GMV by city since the night-service launch?

Net GMV is calculated as delivered-order GMV minus the associated refunded GMV.

| City | Net GMV |
|---|---:|
| Bengaluru | ₹3,21,23,771.74 |
| Mumbai | ₹2,91,64,027.49 |
| Gurugram | ₹1,70,17,372.66 |
| Hyderabad | ₹1,68,15,852.52 |

**Interpretation:** Bengaluru has the highest net GMV, followed by Mumbai. Hyderabad has the lowest net GMV among the four cities.

### Q3. What percentage of post-launch delivered orders occurred during night hours?

- Night orders: 29,343
- Total post-launch delivered orders: 173,726
- Night order share: **16.89%**

**Interpretation:** Approximately 17 out of every 100 delivered orders since launch occurred during the night-service window.

### Q4. How does average order value (AOV) differ between Day and Night?

AOV is calculated as total GMV divided by the number of delivered orders.

| Period | Orders | Total GMV | AOV |
|---|---:|---:|---:|
| Day | 144,383 | ₹8,30,63,651.18 | ₹575.30 |
| Night | 29,343 | ₹1,39,40,154.26 | ₹475.08 |

**Interpretation:** Night AOV is ₹100.22 lower than Day AOV. Night orders therefore generate lower average basket value.

### Q5. How does on-time delivery performance differ between Day and Night?

An order is considered on time when delivered minutes are less than or equal to promised minutes.

| Period | Delivered orders | On-time delivery |
|---|---:|---:|
| Day | 144,383 | 66.58% |
| Night | 29,343 | 80.31% |

**Interpretation:** Night delivery has a higher on-time percentage by 13.73 percentage points. This is an observed difference and does not, by itself, establish why night performance is better.

### Q6. What is the contribution margin per order for Day and Night?

Contribution margin is calculated after deducting rider cost, packaging cost, and allocated night-store cost from net revenue.

Net revenue:

`22% × (GMV − Discounts) + Delivery Fees`

Contribution:

`Net Revenue − Rider Cost − Packaging Cost − Allocated Store Cost`

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| Net revenue | ₹2,00,67,264.76 | ₹33,36,581.57 |
| Rider cost | ₹50,26,270.00 | ₹17,01,894.00 |
| Packaging cost | ₹10,10,681.00 | ₹2,05,401.00 |
| Allocated store cost | ₹0.00 | ₹20,60,800.00 |
| Total contribution | ₹1,40,30,313.76 | −₹6,31,513.43 |
| Contribution per order | **+₹97.17** | **−₹21.52** |

**Interpretation:** Day operations generate positive contribution, while Night operations generate a negative contribution after accounting for fixed night-store costs.

### Q7. Which city has the most negative night contribution margin per order?

| City | Night orders | Total contribution | Contribution per order |
|---|---:|---:|---:|
| Hyderabad | 5,061 | −₹2,63,896.17 | −₹52.14 |
| Gurugram | 5,239 | −₹2,65,379.95 | −₹50.65 |
| Mumbai | 8,973 | −₹84,421.58 | −₹9.41 |
| Bengaluru | 10,070 | −₹17,815.72 | −₹1.77 |

**Answer: Hyderabad has the lowest contribution margin per order at −₹52.14.**

**Additional observation:** Gurugram has the largest total night contribution loss at −₹2,65,379.95. The worst per-order margin and the largest total loss are different measures.

### Q8. What percentage of night customers placed at least two night orders?

- Customers with at least one night order: 8,968
- Customers with two or more night orders: 7,687
- Night repeat rate: **85.72%**

**Interpretation:** A high proportion of customers who tried night service placed at least one additional night order during the observed period.

This is a repeat rate among customers with at least one night order, not among all registered customers.

### Q9. How does the refund rate differ between Day and Night?

Refund rate is calculated as refunded GMV divided by delivered-order GMV. Refund records are linked to their original delivered orders.

| Period | Delivered GMV | Refunded GMV | Refund rate |
|---|---:|---:|---:|
| Day | ₹8,30,63,651.18 | ₹15,03,782.75 | 1.81% |
| Night | ₹1,39,40,154.26 | ₹3,78,998.28 | 2.72% |

**Interpretation:** Night refund rate is 0.91 percentage points higher than Day. This suggests that night orders require additional attention from a customer-experience and refund-management perspective.

### Q10. How many duplicate order rows were removed?

**Answer: 3,702 extra rows.**

Duplicate order IDs were identified and deduplicated, retaining one record per order ID.

The 3,702 figure represents extra records removed through order-ID deduplication. It is not the same as the 1,133 exact duplicate rows identified before city normalization.

### Q11. How many raw order rows contain UTC-stamped timestamps?

**Answer: 102,224 rows.**

These records contain timestamps ending in `Z`, indicating UTC timestamps. They originate from the legacy POS source.

The timestamps were converted to IST before classifying orders into Day and Night periods.

### Q12. How does free delivery affect night orders per assigned experiment user?

The experiment compares customers assigned to free delivery with customers assigned to the control group.

| Experiment group | Assigned users | Night orders | Night orders per assigned user |
|---|---:|---:|---:|
| Control | 20,902 | 13,589 | 0.6501 |
| Free delivery | 21,098 | 15,754 | 0.7467 |

Percentage lift:

`((0.7467 − 0.6501) / 0.6501) × 100`

**Answer: Free delivery is associated with a 14.86% increase in night orders per assigned user.**

**Additional statistical interpretation:**

The separate experiment analysis provides further context:

- Night orders per assigned user increased by approximately 0.0966 orders. The difference was statistically significant (p < 0.001).
- Night conversion increased by approximately 0.35 percentage points, but the difference was not statistically significant (p = 0.377).
- AOV increased by approximately ₹0.99, but the bootstrap confidence interval crossed zero.
- Contribution margin per assigned user was approximately ₹19.17 lower in the free-delivery group. Its 95% bootstrap confidence interval was approximately −₹20.51 to −₹17.89.

**Interpretation:** Free delivery increased night-order frequency, but the additional frequency did not translate into a demonstrated conversion or AOV improvement. It was also associated with lower contribution margin per assigned customer.

Therefore, the frequency increase alone is not sufficient evidence to recommend expanding the free-delivery promotion.

## 4. Overall Business Insights

The analysis highlights five important findings:

1. **Bengaluru leads in net GMV:** It generated the highest net GMV since the night-service launch.
2. **Night demand is meaningful:** Night orders account for 16.89% of post-launch delivered orders.
3. **Night unit economics need improvement:** Night contribution is −₹21.52 per order, compared with +₹97.17 during the Day.
4. **City-level performance varies:** Hyderabad has the lowest night contribution per order, while Gurugram has the largest total night contribution loss.
5. **Free delivery has a trade-off:** It increases night-order frequency, but the experiment results show a negative contribution-margin impact per assigned customer.

## 5. Methodology and Validation

The answers were produced using:

- Python and Pandas for data preparation.
- DuckDB SQL for business-question calculations.
- Cleaned Parquet datasets for delivered orders, refunds, and order economics.
- IST-normalized timestamps for Day/Night classification.
- Original delivered-order IDs to associate refunds with their orders.
- Experiment assignment data to compare free-delivery and control groups.

The SQL queries for all 12 questions are maintained in:

`sql/business_questions.sql`

The analysis can be reproduced by running:

`python src/answer_business_questions.py`

The separate experiment analysis is maintained in:

`src/experiment_analysis.py`

## 6. Conclusion

The analysis shows that Zippto Night Owl has meaningful night demand and strong observed repeat usage, but night operations currently have negative contribution after fixed store costs.

Bengaluru is closest to positive night contribution per order, whereas Hyderabad and Gurugram require greater attention. The free-delivery experiment increased order frequency but also reduced contribution margin per assigned customer.

The business should focus on improving city-level night profitability, monitoring refund performance, and evaluating promotional strategies using both customer activity and contribution economics rather than order volume alone.