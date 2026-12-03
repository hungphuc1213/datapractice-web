# P50, P90 and P99 Delivery Time by City

> Topic: **Distributions** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

Delivery times at **GoFood** (fictional) are right-skewed: most orders are quick, a few take very long. The service-level agreement is written with percentiles, not the mean.

## Data

**`deliveries`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order ID |
| `city` | str | City |
| `minutes` | float | Delivery time in minutes |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(deliveries):
    ...
```

## Requirements

- One row per `city` with the number of `orders`.
- `p50`, `p90`, `p99` = the 50th, 90th and 99th percentiles of `minutes` in the city, using pandas `quantile` with its default linear interpolation.
- Round the three percentiles to **1 decimal**; sort by `city` A → Z.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | City |
| 2 | `orders` | Number of orders |
| 3 | `p50` | Median delivery minutes, 1 decimal |
| 4 | `p90` | 90th percentile, 1 decimal |
| 5 | `p99` | 99th percentile, 1 decimal |

**Sorting:** `city` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| city | orders | p50 | p90 | p99 |
|---|---|---|---|---|
| Da Nang | 22 | 27.8 | 47.6 | 61.2 |
| HCMC | 19 | 29 | 38.5 | 41.7 |
| Hanoi | 20 | 27.8 | 44.9 | 53.9 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
