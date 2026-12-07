# KPI Reporting & Business Case Studies

A KPI is a number someone makes a decision with. The formulas are rarely hard; what goes wrong is the **definition**: the wrong base, the wrong period, a boundary off by one, an average of ratios. This topic is about getting the definition right.

## 1. Every ratio has a base

| KPI | Formula | Common mistake |
|---|---|---|
| Conversion rate | orders ÷ visitors | inverted |
| Average order value (AOV) | revenue ÷ orders | revenue ÷ visitors (= revenue per visitor) |
| Growth | current ÷ previous − 1 | dividing by the current value |
| Target attainment | actual ÷ target | target ÷ actual |
| Margin | (revenue − cost) ÷ **revenue** | ÷ cost (that is markup) |
| Churn rate | leavers ÷ customers at the **start** | ÷ customers at the end |
| CAC | marketing cost ÷ **new** customers | ÷ orders |
| ROAS | revenue ÷ marketing cost | inverted |

Say it out loud: "conversion = orders **out of** visitors". The word after "out of" is the denominator.

## 2. Totals first, then ratios

A yearly rate is the ratio of yearly totals, not the average of monthly rates:

![Ratio of totals vs average of ratios](/lessons/excel-kpi-reporting-case-studies/ratio-of-totals.svg)

```text
=ROUND(SUM(orders)/SUM(visitors),4)          right: weighted by traffic
=AVERAGE(orders/visitors)                    wrong: a quiet month weighs like a busy one
```

## 3. Periods and comparisons

```text
=ROUND(D3/D2-1,4)                     month-over-month (relative references, filled down)
=ROUND(C2/F2-1,4)                     year-over-year
=IFERROR(ROUND(C2/F2-1,4),"New")      no base -> label it, do not show #DIV/0!
```

Absolute change (variance) and relative change (growth) answer different questions; report both.

## 4. Thresholds and statuses

![KPI status thresholds](/lessons/excel-kpi-reporting-case-studies/status-thresholds.svg)

```text
=IF(B2>=1,"On target",IF(B2>=0.9,"Close","Behind"))
=IF(AND(cac<=settings!$B$2, roas>=settings!$C$2),"Scale","Fix")
```

Thresholds live in a settings cell (absolute reference), boundaries are inclusive unless the definition says otherwise, and a decision that needs two conditions uses AND.

## 5. Ranking and concentration

```text
=RANK.EQ(C2,$C$2:$C$9,0)                                 1 = biggest
=LARGE($C$2:$C$9,1)+LARGE($C$2:$C$9,2)+LARGE($C$2:$C$9,3)  top 3, wherever they are
=INDEX(months, MATCH(MAX(revenue), revenue, 0))           WHEN the maximum happened
```

A Pareto share (top 3 ÷ total) shows how dependent the business is on a few stores, customers or products.

## 6. Before you send a KPI pack

1. Write the definition of each KPI next to it (numerator, denominator, period).
2. Check one row by hand.
3. Check totals: shares add up to 100%, customers_end = next month's start.
4. Round only at the end, to the precision the reader needs (4 decimals for rates shown as %).
5. Look for cases with no base (new stores, zero orders) and decide how to show them.
