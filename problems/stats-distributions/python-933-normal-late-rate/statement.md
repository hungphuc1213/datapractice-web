# Estimate the Late-Delivery Rate with the Normal Distribution

> Topic: **Distributions** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ZipRide**. Marketing wants to print a delivery promise per zone and asks: if delivery times are roughly normal, what share of orders would arrive later than the promise? Compare that estimate with what really happened.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `zone` | str | Delivery zone |
| `minutes` | float | Delivery time (minutes) |

**`sla`**

| Column | Type | Description |
|---|---|---|
| `zone` | str | Delivery zone |
| `promise_min` | int | Promised delivery time (minutes) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries, sla):
    ...
```

## Requirements

- One row per zone of `sla`.
- `mean_min` and `sd_min` = mean and **sample** standard deviation (`ddof=1`) of `minutes`, **2 decimals**.
- `z` = (promise_min − mean) / sd, **2 decimals**.
- `est_late_pct` = P(X > promise) under a normal distribution × 100 = `50 × math.erfc(z / sqrt(2))`, **2 decimals** (from the unrounded z).
- `actual_late_pct` = % of orders with `minutes > promise_min`, **2 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `zone` | Zone |
| 2 | `mean_min` | Mean minutes |
| 3 | `sd_min` | Sample SD |
| 4 | `z` | z-score of the promise |
| 5 | `est_late_pct` | Normal estimate of late orders (%) |
| 6 | `actual_late_pct` | Observed late orders (%) |

**Sorting:** `zone` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| zone | mean_min | sd_min | z | est_late_pct | actual_late_pct |
|---|---|---|---|---|---|
| Zone A | 29.39 | 8.32 | 1.03 | 15.04 | 13.89 |
| Zone B | 37.67 | 6.43 | 1.45 | 7.34 | 9.09 |
| Zone C | 44.35 | 6.79 | 2.01 | 2.22 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
