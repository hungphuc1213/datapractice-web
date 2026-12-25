# ABC Analysis of the Assortment

> Topic: **Assortment and Stock** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The warehouse can count only a few products every day. ABC analysis tells it where to start: a small group of products usually brings most of the revenue.

## Data

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sku` | str | Product; several lines per product |
| `revenue` | int | Revenue of the line (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(sales):
    ...
```

## Requirements

- One row per `sku` with its total `revenue`, from the largest to the smallest.
- `cum_share_pct` = cumulative share of total revenue, this product included, 2 decimals.
- `abc_class` looks at the cumulative share **before** this product: below 80 → `A`, below 95 → `B`, otherwise `C`. The product that crosses 80% therefore still belongs to A.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | Product |
| 2 | `revenue` | Total revenue |
| 3 | `cum_share_pct` | Cumulative share (%) |
| 4 | `abc_class` | A, B or C |

**Sorting:** `revenue` descending, then `sku` A → Z. **Row order is checked.**

## Example output on the sample data (10/12 rows)

| sku | revenue | cum_share_pct | abc_class |
|---|---|---|---|
| P07 | 22620000 | 42.48 | A |
| P14 | 8470000 | 58.38 | A |
| P04 | 6230000 | 70.08 | A |
| P21 | 4340000 | 78.23 | A |
| P28 | 2660000 | 83.23 | A |
| P11 | 1830000 | 86.67 | B |
| P15 | 1760000 | 89.97 | B |
| P22 | 1390000 | 92.58 | B |
| P08 | 1360000 | 95.14 | B |
| P25 | 1280000 | 97.54 | C |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
