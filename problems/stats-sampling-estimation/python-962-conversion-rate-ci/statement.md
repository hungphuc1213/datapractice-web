# 95% Confidence Interval of the Conversion Rate

> Topic: **Sampling & Estimation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

The marketing team at **LearnLoop** (fictional) wants each channel's conversion rate with a 95% confidence interval, so they stop over-reading small differences.

## Data

**`daily_traffic`**

| Column | Type | Description |
|---|---|---|
| `day` | datetime64 | Day |
| `channel` | str | Traffic channel |
| `sessions` | int | Sessions that day |
| `conversions` | int | Sessions that converted |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_traffic):
    ...
```

## Requirements

- Per `channel`: total `sessions` and conversion_rate = total conversions / total sessions.
- se = √(p × (1 − p) / n) with n = total sessions of the channel; CI = p ± 1.96 × se.
- Round `conversion_rate`, `ci_low`, `ci_high` to **4 decimals**; sort by `conversion_rate` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `sessions` | Total sessions |
| 3 | `conversion_rate` | Pooled conversion rate, 4 decimals |
| 4 | `ci_low` | Lower bound of the 95% CI, 4 decimals |
| 5 | `ci_high` | Upper bound of the 95% CI, 4 decimals |

**Sorting:** `conversion_rate` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| channel | sessions | conversion_rate | ci_low | ci_high |
|---|---|---|---|---|
| Paid search | 10452 | 0.0541 | 0.0497 | 0.0584 |
| Organic | 11227 | 0.0321 | 0.0288 | 0.0353 |
| Social | 7537 | 0.015 | 0.0122 | 0.0177 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
