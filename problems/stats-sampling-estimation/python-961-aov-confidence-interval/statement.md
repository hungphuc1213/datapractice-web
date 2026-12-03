# Standard Error and 95% CI of the AOV

> Topic: **Sampling & Estimation** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

**BeanBox** (fictional) sampled some delivery orders from last month. Report the average order value (AOV) with its uncertainty: the standard error and a 95% confidence interval.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID |
| `amount` | float | Order value (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- `sd` = sample standard deviation (n − 1); `se` = sd / √n.
- 95% CI = mean ± 1.96 × se (use the unrounded values).
- Round `mean`, `sd`, `se`, `ci_low`, `ci_high` to **2 decimals**. Return one row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `n` | Number of orders |
| 2 | `mean` | Mean order value, 2 decimals |
| 3 | `sd` | Sample standard deviation, 2 decimals |
| 4 | `se` | Standard error of the mean, 2 decimals |
| 5 | `ci_low` | Lower bound of the 95% CI, 2 decimals |
| 6 | `ci_high` | Upper bound of the 95% CI, 2 decimals |

**Sorting:** one row. **Row order is checked.**

## Example output on the sample data (1/1 rows)

| n | mean | sd | se | ci_low | ci_high |
|---|---|---|---|---|---|
| 30 | 296.19 | 138.92 | 25.36 | 246.47 | 345.9 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
