# Flag Delivery Outliers with IQR and z-score

> Topic: **Spread & Outliers** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

**GoFood** (fictional) wants to review unusual deliveries before the weekly ops meeting. Flag every order that is an outlier by the IQR rule, by the z-score rule, or both.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID (unique) |
| `minutes` | float | Delivery time in minutes |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries):
    ...
```

## Requirements

- IQR rule: Q1 and Q3 with pandas `quantile` (default linear interpolation); an outlier is below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR.
- z-score rule: z = (minutes − mean) / sample sd (n − 1); an outlier has |z| > 2.5. Mean and sd use every order.
- Return only orders flagged by **at least one** rule, with `iqr_flag` and `z_flag` as 1 / 0, sorted by `order_id`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | Order ID |
| 2 | `minutes` | Delivery minutes |
| 3 | `iqr_flag` | 1 if outside the IQR fences, else 0 |
| 4 | `z_flag` | 1 if |z| > 2.5, else 0 |

**Sorting:** `order_id` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| order_id | minutes | iqr_flag | z_flag |
|---|---|---|---|
| 5001 | 57.6 | 1 | 0 |
| 5011 | 60.7 | 1 | 1 |
| 5024 | 8.5 | 1 | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
