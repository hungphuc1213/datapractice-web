# One-Sample t-Test: Is the Average Delivery Above the 30-Minute SLA?

> Topic: **Hypothesis Testing** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShipNow** (fictional). The contract says the average delivery must not exceed 30 minutes. A sample mean of 31 could be noise. Test H₀: μ ≤ 30 against H₁: μ > 30 for each city at α = 5%.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `delivery_id` | int | Delivery |
| `city` | str | City |
| `minutes` | float | Delivery time (minutes) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries):
    ...
```

## Requirements

- One row per `city` with `n` (number of deliveries) and `mean_min` (**2 decimals**).
- `t_stat` = (mean − 30) / (s / √n), s = sample SD (`ddof=1`); **3 decimals**.
- `breach` = `'yes'` if t_stat > **1.645** (one-sided 5% critical value for large n), else `'no'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `n` | Deliveries |
| 3 | `mean_min` | Mean minutes |
| 4 | `t_stat` | t statistic |
| 5 | `breach` | 'yes' or 'no' |

**Sorting:** `city` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| city | n | mean_min | t_stat | breach |
|---|---|---|---|---|
| Da Nang | 40 | 26.1 | -3.263 | no |
| HCMC | 40 | 32.01 | 1.76 | yes |
| Hanoi | 40 | 26.44 | -2.662 | no |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
