# Average of Averages: the Right Way and the Wrong Way

> Topic: **Central Tendency** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **MartGo**, a (fictional) convenience-store chain. The monthly report only keeps each store's AOV. A regional manager averaged those AOVs to get the region's AOV, and the number looks far too high: one flagship store sells most of the orders at a low basket size.

## Data

**`store_month`**

| Column | Type | Description |
|---|---|---|
| `region` | str | Region |
| `store` | str | Store code |
| `orders` | int | Orders this month |
| `aov` | int | Average order value of the store (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(store_month):
    ...
```

## Requirements

- One row per `region`.
- `true_aov` = total revenue / total orders of the region, where a store's revenue = `orders × aov`; round to **0 decimals**.
- `naive_aov` = simple mean of the stores' `aov` (the manager's number), **0 decimals**.
- `gap_pct` = (naive_aov − true_aov) / true_aov × 100 using the unrounded values, **2 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | Region |
| 2 | `true_aov` | Order-weighted AOV |
| 3 | `naive_aov` | Mean of store AOVs |
| 4 | `gap_pct` | How much the naive number overstates (%) |

**Sorting:** `region` A → Z. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| region | true_aov | naive_aov | gap_pct |
|---|---|---|---|
| North | 143135 | 218000 | 52.3 |
| South | 148198 | 222500 | 50.14 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
