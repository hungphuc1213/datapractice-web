# MRR Bridge and Quick Ratio

> Topic: **Subscription Revenue and MRR** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. The movements of six months are ready. Roll the MRR forward from month to month and show how much was won for every dong that was lost.

## Data

**`movements`**

| Column | Type | Description |
|---|---|---|
| `month` | datetime64 | Month |
| `type` | str | new, reactivation, expansion, contraction or churn |
| `amount` | int | Amount, always positive (thousand VND) |

**`opening`**

| Column | Type | Description |
|---|---|---|
| `month` | datetime64 | First month |
| `mrr` | int | MRR at the start of that month (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(movements, opening):
    ...
```

## Requirements

- `gained` = new + reactivation + expansion, `lost` = contraction + churn. A type without rows counts as 0.
- `closing_mrr` = opening + gained − lost, and it is the opening MRR of the next month.
- `growth_pct` = change of the MRR in the month in %, 1 decimal.
- `quick_ratio` = gained / lost, 2 decimals, `NaN` when nothing was lost.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | Month |
| 2 | `opening_mrr` | MRR at the start |
| 3 | `gained` | MRR won |
| 4 | `lost` | MRR lost |
| 5 | `closing_mrr` | MRR at the end |
| 6 | `growth_pct` | Growth in the month |
| 7 | `quick_ratio` | Gained / lost |

**Sorting:** `month`. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| month | opening_mrr | gained | lost | closing_mrr | growth_pct | quick_ratio |
|---|---|---|---|---|---|---|
| 2026-01-01 | 56800 | 27300 | 16700 | 67400 | 18.7 | 1.63 |
| 2026-02-01 | 67400 | 20600 | 10400 | 77600 | 15.1 | 1.98 |
| 2026-03-01 | 77600 | 16300 | 5600 | 88300 | 13.8 | 2.91 |
| 2026-04-01 | 88300 | 23200 | 0 | 111500 | 26.3 |  |
| 2026-05-01 | 111500 | 14400 | 3300 | 122600 | 10 | 4.36 |
| 2026-06-01 | 122600 | 29800 | 5100 | 147300 | 20.1 | 5.84 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
