# M2 - Unit Economics and Night-Service Profitability Report

## 1. Objective

The objective of this analysis was to evaluate the financial performance of Zippto's day and night grocery delivery operations. The analysis calculates net revenue, operating costs and contribution margin at order, city and hour-band levels.

The night service operates from 00:00 to before 04:00 IST and was launched on 28 September 2026.

The analysis uses delivered orders from the launch date onward and includes the fixed night-store cost for every night-enabled store-night.

## 2. Data and cost assumptions

The analysis used:

- `data/processed/delivered_orders.parquet`
- `data/raw/dataset/stores.csv`
- `data/raw/dataset/cost_rider_by_hour.csv`
- `data/raw/dataset/cost_sheet.json`

The cost assumptions supplied with the dataset were:

| Cost component | Assumption |
|---|---:|
| Gross margin on goods | 22% |
| Packaging cost per order | ₹7 |
| Night store cost per store per night | ₹2,300 |
| Rider cost, 00:00-03:59 | ₹58 per order |
| Rider cost, 04:00-05:59 | ₹42 per order |
| Rider cost, 06:00-21:59 | ₹34 per order |
| Rider cost, 22:00-23:59 | ₹42 per order |

The analysis covers 173,726 delivered orders from 28 September 2026 through 22 November 2026.

## 3. Contribution margin methodology

The following calculations were applied consistently.

### 3.1 Net revenue

Net revenue is calculated as:

**Net Revenue = 22% × (GMV - Discounts) + Delivery Fees**

This represents the gross margin earned on merchandise after discounts, plus delivery fees.

### 3.2 Operating costs

Operating costs include:

- Rider cost, based on the order's delivery hour.
- Packaging cost of ₹7 per delivered order.
- Fixed night-store cost for night-enabled stores.

### 3.3 Contribution before fixed store cost

**Contribution Before Store Cost = Net Revenue - Rider Cost - Packaging Cost**

### 3.4 Contribution after fixed store cost

For night orders:

**Contribution After Store Cost = Contribution Before Store Cost - Allocated Night Store Cost**

Day orders do not incur the fixed night-store cost.

The fixed cost is allocated across the night orders belonging to the relevant store and service night.

### 3.5 Contribution margin per order

**Contribution Margin per Order = Contribution After Store Cost / Number of Delivered Orders**

This metric helps compare the profitability of different operating periods and cities.

## 4. Overall day versus night performance

| Metric | Day | Night |
|---|---:|---:|
| Delivered orders | 144,383 | 29,343 |
| GMV | ₹8,30,63,651.18 | ₹1,39,40,154.26 |
| Discounts | ₹16,93,106.82 | ₹3,18,078.94 |
| Delivery fees | ₹21,65,745.00 | ₹3,39,725.00 |
| Net revenue | ₹2,00,67,264.76 | ₹33,36,581.57 |
| Rider cost | ₹50,26,270.00 | ₹17,01,894.00 |
| Packaging cost | ₹10,10,681.00 | ₹2,05,401.00 |
| Fixed night-store cost | ₹0 | ₹20,60,800.00 |
| Contribution before store cost | ₹1,40,30,313.76 | ₹14,29,286.57 |
| Contribution after store cost | ₹1,40,30,313.76 | -₹6,31,513.43 |
| Contribution margin per order | ₹97.17 | -₹21.52 |

### Key observation

Day operations generate a positive contribution of ₹97.17 per order.

Night operations generate a positive contribution of approximately ₹48.71 per order before fixed store costs. However, after allocating the night-store cost, the contribution becomes negative at ₹21.52 per order.

This shows that night operations generate revenue but do not currently cover their full operating and fixed costs.

## 5. City and hour-band analysis

Orders were divided into six hour bands:

- Night: 00:00-03:59
- Early morning: 04:00-07:59
- Morning: 08:00-11:59
- Afternoon: 12:00-15:59
- Evening: 16:00-19:59
- Late evening: 20:00-23:59

The following table shows contribution margin per order after applicable costs.

| City | Night | Early morning | Morning | Afternoon | Evening | Late evening |
|---|---:|---:|---:|---:|---:|---:|
| Bengaluru | -₹1.77 | ₹100.88 | ₹97.19 | ₹99.62 | ₹96.97 | ₹94.44 |
| Gurugram | -₹50.65 | ₹95.82 | ₹98.52 | ₹98.96 | ₹98.29 | ₹95.43 |
| Hyderabad | -₹52.14 | ₹99.90 | ₹96.47 | ₹98.05 | ₹97.89 | ₹95.72 |
| Mumbai | -₹9.41 | ₹96.56 | ₹97.80 | ₹98.52 | ₹97.32 | ₹95.52 |

### Key observations

1. Night is the only loss-making hour band in all four cities after fixed night-store costs.
2. The other five hour bands have positive contribution margins across all four cities.
3. Hyderabad has the lowest night contribution margin per order at -₹52.14.
4. Gurugram follows at -₹50.65 per order.
5. Bengaluru is closest to night break-even at -₹1.77 per order.
6. Mumbai has a night contribution margin of -₹9.41 per order.

The results indicate that night-service profitability is a specific operating challenge rather than a general problem across all hours.

## 6. Night profitability by city

| City | Night orders | Net revenue | Rider cost | Packaging cost | Fixed store cost | Contribution after fixed cost | Margin per order |
|---|---:|---:|---:|---:|---:|---:|---:|
| Hyderabad | 5,061 | ₹5,80,268.83 | ₹2,93,538 | ₹35,427 | ₹5,15,200 | -₹2,63,896.17 | -₹52.14 |
| Gurugram | 5,239 | ₹5,90,355.05 | ₹3,03,862 | ₹36,673 | ₹5,15,200 | -₹2,65,379.95 | -₹50.65 |
| Mumbai | 8,973 | ₹10,14,023.42 | ₹5,20,434 | ₹62,811 | ₹5,15,200 | -₹84,421.58 | -₹9.41 |
| Bengaluru | 10,070 | ₹11,51,934.28 | ₹5,84,060 | ₹70,490 | ₹5,15,200 | -₹17,815.72 | -₹1.77 |

### City-level interpretation

- Hyderabad has the lowest contribution margin per night order.
- Gurugram has the largest total night contribution loss, approximately ₹2.65 lakh.
- Mumbai has a smaller loss per order than Hyderabad and Gurugram.
- Bengaluru performs closest to break-even, although its total night contribution remains negative.

Both total loss and contribution per order should be considered when making city-level decisions.

## 7. Fixed night-store cost validation

The night service operated across 16 night-enabled stores, with four stores in each city.

The analysis covered 56 service nights from 28 September through 22 November 2026.

| Validation item | Value |
|---|---:|
| Night-enabled stores | 16 |
| Service nights | 56 |
| Total store-nights | 896 |
| Cost per store-night | ₹2,300 |
| Store-nights with orders | 896 |
| Store-nights with zero orders | 0 |
| Total fixed night-store cost | ₹20,60,800 |

Calculation:

**16 stores × 56 nights = 896 store-nights**

**896 × ₹2,300 = ₹20,60,800**

The total fixed cost allocated across night orders equals ₹20,60,800, with a difference of zero against the expected amount.

All 896 store-nights had orders. Therefore, no zero-order store-night cost was omitted from the allocation.

## 8. Business findings

The analysis provides the following findings:

1. Day operations are financially stronger, generating ₹97.17 contribution per order.
2. Night operations lose ₹21.52 per order after fixed store costs.
3. Night operations generated 29,343 delivered orders during the post-launch period.
4. Hyderabad and Gurugram require the greatest attention because of their low night contribution margins.
5. Bengaluru is closest to night break-even.
6. Fixed night-store costs are a major part of the night profitability calculation and must not be ignored.
7. The other five hour bands remain contribution-positive across all four cities.

## 9. Business recommendations

Based on the available data:

- Avoid expanding night operations uniformly across all cities until profitability improves.
- Prioritise cost and operational reviews in Hyderabad and Gurugram.
- Study Bengaluru's closer-to-break-even performance to identify practices that may be useful elsewhere.
- Review rider costs, order density, delivery fees and store utilisation during night hours.
- Monitor contribution after fixed store costs rather than judging performance only by order volume or GMV.
- Reassess city-level profitability periodically before making expansion decisions.

These recommendations are based on the observed historical period and the supplied cost assumptions. They do not establish that reducing service hours or closing stores would automatically improve profitability.

## 10. Tools and validation

The analysis was performed using Python, Pandas and DuckDB.

Primary project script:

- `src/analyze_unit_economics.py`

Generated outputs:

- `data/processed/orders_with_economics.parquet`
- `data/processed/economics_city_hour.csv`
- `data/processed/economics_day_night.csv`
- `data/processed/economics_night_city.csv`

Validation included:

- Comparing day and night order totals with the post-launch delivered-order dataset.
- Checking city and hour-band summaries.
- Reconciling allocated fixed store cost against 896 store-nights.
- Confirming that all night orders received fixed-cost allocation.
- Cross-checking the night-city results against the city/hour-band summary.

## 11. Conclusion

The unit economics analysis shows a clear difference between day and night operations. Day orders generate a positive contribution margin, while night orders become loss-making after fixed night-store costs are included.

Although night demand is meaningful, the current cost structure does not support uniform expansion across all cities. Hyderabad and Gurugram deserve priority attention, while Bengaluru is closest to break-even.

The analysis demonstrates why operational decisions should consider contribution margin after all relevant costs rather than relying only on GMV, revenue or order volume.