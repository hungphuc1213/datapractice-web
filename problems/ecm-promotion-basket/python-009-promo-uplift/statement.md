# Uplift Against a Weekday Baseline

> Topic: **Promotions and Market Basket** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. A promotion ran from Friday 26 to Sunday 28 June 2026. Weekends always sell more, so comparing it with an average day would flatter the campaign.

## Data

**`daily_sales`**

| Column | Type | Description |
|---|---|---|
| `store` | str | Store |
| `sale_date` | datetime64 | Day, 1 to 28 June 2026 |
| `units` | int | Units sold |
| `promo` | str | 'yes' on promotion days |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(daily_sales):
    ...
```

## Requirements

- Baseline of a promotion day = average `units` of the same store on the **same weekday**, using only days **without** promotion.
- `baseline_units` and `promo_units` = sum over the promotion days; `incremental_units` = the difference. Baseline and increment: 1 decimal.
- `uplift_pct` = `incremental_units` / `baseline_units` × 100 (from unrounded values), 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `store` | Store |
| 2 | `promo_units` | Units on promotion days |
| 3 | `baseline_units` | Expected without promotion |
| 4 | `incremental_units` | Extra units |
| 5 | `uplift_pct` | Uplift (%) |

**Sorting:** `store` A → Z. **Row order is checked.**

## Example output on the sample data (2/2 rows)

| store | promo_units | baseline_units | incremental_units | uplift_pct |
|---|---|---|---|---|
| Store A | 814 | 593.7 | 220.3 | 37.11 |
| Store B | 969 | 705 | 264 | 37.45 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
