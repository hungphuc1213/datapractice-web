# Which Store Has the Most Stable Revenue?

> Topic: **Spread & Outliers** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

**FreshMart** (fictional) runs stores of very different sizes. The finance team wants to know which store has the most **stable** daily revenue. Comparing standard deviations is unfair when means differ, so they also want the coefficient of variation (CV).

## Data

**`daily_revenue`**

| Column | Type | Description |
|---|---|---|
| `day` | datetime64 | Sales day |
| `store` | str | Store |
| `revenue` | float | Revenue that day (USD) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_revenue):
    ...
```

## Requirements

- One row per `store`.
- `sd_revenue` is the **sample** standard deviation (divide by n − 1, the pandas default).
- `cv_pct` = sd / mean × 100, computed from the unrounded values.
- Round `mean_revenue`, `sd_revenue` and `cv_pct` to **2 decimals**; sort by `cv_pct` from low to high (most stable first).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `mean_revenue` | Mean daily revenue, 2 decimals |
| 3 | `sd_revenue` | Sample standard deviation, 2 decimals |
| 4 | `cv_pct` | Coefficient of variation in %, 2 decimals |

**Sorting:** `cv_pct` ascending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| store | mean_revenue | sd_revenue | cv_pct |
|---|---|---|---|
| District 1 | 5197.45 | 927.39 | 17.84 |
| District 3 | 3288 | 782.83 | 23.81 |
| Binh Thanh | 6114.57 | 1548.67 | 25.33 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
