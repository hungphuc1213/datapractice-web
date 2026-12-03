# Trimmed Mean of Basket Size by Store

> Topic: **Central Tendency** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **MartGo** (fictional). A few corporate orders worth millions sit among normal baskets, so the mean basket per store jumps around. The ops lead wants a typical value that still uses most orders.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `store` | str | Store code |
| `basket_k` | int | Basket value (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- One row per `store`.
- `mean_k` = mean of `basket_k`; `median_k` = median.
- `trimmed_mean_k` = 10% trimmed mean: sort the store's values, drop `k = int(n × 0.1)` values at **each** end, average the rest.
- Round every number to **1 decimal**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `mean_k` | Mean |
| 3 | `median_k` | Median |
| 4 | `trimmed_mean_k` | 10% trimmed mean |

**Sorting:** `store` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| store | mean_k | median_k | trimmed_mean_k |
|---|---|---|---|
| Q1 | 309.8 | 172 | 214.8 |
| Q3 | 288.3 | 162 | 162.6 |
| Q7 | 451.3 | 166.5 | 353.8 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
