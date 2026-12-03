# Pearson or Spearman When There Is an Outlier

> Topic: **Correlation & Linear Regression** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

One **FreshMart** (fictional) store inside an airport earns several times more than the others with a small team. Compare Pearson's r with Spearman's rank correlation between `staff` and `revenue`.

## Data

**`stores`**

| Column | Type | Description |
|---|---|---|
| `store_id` | int | Store ID |
| `staff` | int | Number of staff (many stores share the same value) |
| `revenue` | float | Monthly revenue (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(stores):
    ...
```

## Requirements

- Two rows: `method` = `'pearson'` then `'spearman'`, with the correlation `r` between `staff` and `revenue`.
- Spearman = Pearson correlation of the ranks, where tied values get their **average** rank (`x.rank().corr(y.rank())` does exactly this: `rank()` gives average ranks by default).
- Round `r` to **4 decimals**.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `method` | `pearson` or `spearman` |
| 2 | `r` | Correlation, 4 decimals |

**Sorting:** `pearson` then `spearman`. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| method | r |
|---|---|
| pearson | 0.0659 |
| spearman | 0.7854 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
