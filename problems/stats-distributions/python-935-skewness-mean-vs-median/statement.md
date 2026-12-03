# Read the Shape: Mean vs Median by Category

> Topic: **Distributions** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopHub** (fictional). Before choosing mean or median for each category in the monthly report, tag the shape of its order-value distribution with a quick rule.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | int | Order |
| `category` | str | Category |
| `amount_k` | int | Order value (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(orders):
    ...
```

## Requirements

- One row per `category` with `mean_k` and `median_k` (**1 decimal**).
- `shape` from the unrounded ratio mean / median: `'right-skewed'` if > 1.05, `'left-skewed'` if < 0.95, else `'symmetric'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | Category |
| 2 | `mean_k` | Mean |
| 3 | `median_k` | Median |
| 4 | `shape` | Shape label |

**Sorting:** `category` A → Z. **Row order is checked.**

## Example output on the sample data (3/3 rows)

| category | mean_k | median_k | shape |
|---|---|---|---|
| Beauty | 811.7 | 852 | symmetric |
| Books | 304.3 | 278 | right-skewed |
| Electronics | 503.3 | 496 | symmetric |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
