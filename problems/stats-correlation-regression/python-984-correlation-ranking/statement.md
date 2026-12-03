# Which Metric Moves With Revenue? Rank Correlations by Strength

> Topic: **Correlation & Linear Regression** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **ShopHub** (fictional). Before building a model, the team wants a quick look: which weekly metric is most strongly related to revenue, in either direction?

## Data

**`weekly`**

| Column | Type | Description |
|---|---|---|
| `week` | int | Week |
| `revenue_m` | float | Revenue (million VND) |
| `visits` | int | Website visits |
| `ad_spend_m` | float | Ad spend (million VND) |
| `discount_pct` | float | Average discount (%) |
| `avg_rating` | float | Average rating |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(weekly):
    ...
```

## Requirements

- One row per metric: `visits`, `ad_spend_m`, `discount_pct`, `avg_rating`.
- `r` = Pearson correlation with `revenue_m`, **3 decimals**.
- `strength` from |r| (unrounded): `'strong'` if ≥ 0.7, `'moderate'` if ≥ 0.4, else `'weak'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `metric` | Metric |
| 2 | `r` | Pearson r with revenue |
| 3 | `strength` | Strength label |

**Sorting:** |r| from strongest to weakest. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| metric | r | strength |
|---|---|---|
| visits | -0.678 | moderate |
| discount_pct | 0.627 | moderate |
| avg_rating | -0.475 | moderate |
| ad_spend_m | -0.223 | weak |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
