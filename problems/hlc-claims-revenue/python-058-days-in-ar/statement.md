# How Many Days until the Money Arrives?

> Topic: **Insurance Claims and Revenue** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital. The hospital earns more every month, yet the bank account stays flat. Calculate how many days of revenue are still waiting to be paid.

## Data

**`months`**

| Column | Type | Description |
|---|---|---|
| `month` | datetime64 | Month (rows are not sorted) |
| `net_revenue` | int | Revenue of the month (million VND) |
| `receivables_end` | int | Unpaid invoices at the end of the month (million VND) |
| `cash_collected` | int | Cash received in the month (million VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(months):
    ...
```

## Requirements

- `days_in_ar` = receivables at the end of the month / average revenue per **calendar day** of the last three months (this month and the two before). 1 decimal, `NaN` for the first two months.
- `collection_pct` = cash collected / revenue, both added up since January, × 100, 1 decimal.
- `trend` compares the unrounded `days_in_ar` with the month before: `slower` when it rose, `faster` otherwise, empty text when one of the two is missing.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | Month |
| 2 | `days_in_ar` | Days in A/R |
| 3 | `collection_pct` | Collected since January |
| 4 | `trend` | Trend |

**Sorting:** `month`. **Row order is checked.**

## Example output on the sample data (8/8 rows)

| month | days_in_ar | collection_pct | trend |
|---|---|---|---|
| 2026-01-01 |  | 85.1 |  |
| 2026-02-01 |  | 79.3 |  |
| 2026-03-01 | 46.4 | 77.8 |  |
| 2026-04-01 | 44.5 | 80.6 | faster |
| 2026-05-01 | 49 | 82.5 | slower |
| 2026-06-01 | 67.5 | 81.3 | slower |
| 2026-07-01 | 60.9 | 83.4 | faster |
| 2026-08-01 | 51.3 | 82.7 | faster |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
