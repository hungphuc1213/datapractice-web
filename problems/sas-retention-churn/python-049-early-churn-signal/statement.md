# Who Is Quietly Leaving?

> Topic: **Retention and Churn** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Customers rarely complain before they cancel. They simply use the product less. Build the call list for the customer-success team.

## Data

**`accounts`**

| Column | Type | Description |
|---|---|---|
| `account` | str | Account |
| `mrr` | int | MRR (thousand VND) |
| `renewal_date` | datetime64 | Next renewal |

**`weekly_usage`**

| Column | Type | Description |
|---|---|---|
| `account` | str | Account |
| `week_start` | datetime64 | Monday, from 2026-05-04 to 2026-06-22; no row when there was no activity |
| `actions` | int | Actions in the week |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(accounts, weekly_usage):
    ...
```

## Requirements

- `before` = actions in the four weeks before 2026-06-01, `recent` = actions in the four weeks from 2026-06-01. No rows means 0.
- `change_pct` = recent / before − 1 in %, 1 decimal, `NaN` when `before` is 0.
- `days_to_renewal` = days from 2026-06-30 to the renewal.
- Usage is falling when the unrounded change is −40% or worse. `risk`: falling and renewal within 60 days → `Call this week`; falling → `Watch`; otherwise `OK`.
- `mrr_at_risk` = MRR of falling accounts, otherwise 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `account` | Account |
| 2 | `before` | Actions in May |
| 3 | `recent` | Actions in June |
| 4 | `change_pct` | Change |
| 5 | `days_to_renewal` | Days to the renewal |
| 6 | `risk` | Recommended action |
| 7 | `mrr_at_risk` | MRR at risk |

**Sorting:** `mrr_at_risk` descending, then `account`. **Row order is checked.**

## Example output on the sample data (10/14 rows)

| account | before | recent | change_pct | days_to_renewal | risk | mrr_at_risk |
|---|---|---|---|---|---|---|
| A02 | 180 | 0 | -100 | 123 | Watch | 10900 |
| A11 | 59 | 9 | -84.7 | 106 | Watch | 9800 |
| A08 | 149 | 31 | -79.2 | 53 | Call this week | 8300 |
| A12 | 210 | 98 | -53.3 | 110 | Watch | 7200 |
| A01 | 151 | 48 | -68.2 | 129 | Watch | 6700 |
| A04 | 59 | 27 | -54.2 | 21 | Call this week | 2700 |
| A03 | 225 | 264 | 17.3 | 72 | OK | 0 |
| A05 | 0 | 156 |  | 87 | OK | 0 |
| A06 | 165 | 167 | 1.2 | 121 | OK | 0 |
| A07 | 87 | 58 | -33.3 | 41 | OK | 0 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
