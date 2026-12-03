# Weighted AOV by Channel

> Topic: **Central Tendency** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

**ShopSphere** (fictional) reports one average order value (AOV) per channel per month in `channel_months`. A manager averaged the monthly AOVs and got a number that does not match finance. Show both the simple average and the correct order-weighted AOV for each channel.

## Data

**`channel_months`**

| Column | Type | Description |
|---|---|---|
| `month` | datetime64 | First day of the month |
| `channel` | str | Sales channel |
| `orders` | int | Orders in that month |
| `aov` | float | Average order value of that month (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(channel_months):
    ...
```

## Requirements

- One row per `channel`.
- `simple_avg_aov` = plain average of the monthly `aov` values, rounded to **2 decimals**.
- `weighted_aov` = total revenue / total orders = `sum(orders × aov) / sum(orders)`, rounded to **2 decimals**.
- Sort by `weighted_aov` from high to low.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | Channel |
| 2 | `simple_avg_aov` | Average of monthly AOVs, 2 decimals |
| 3 | `weighted_aov` | Order-weighted AOV, 2 decimals |

**Sorting:** `weighted_aov` descending. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| channel | simple_avg_aov | weighted_aov |
|---|---|---|
| Web | 308.9 | 322.06 |
| App | 325.06 | 321.75 |
| Marketplace | 300.53 | 283.58 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
