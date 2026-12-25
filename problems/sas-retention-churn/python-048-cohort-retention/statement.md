# Cohort Retention Table

> Topic: **Retention and Churn** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Onboarding was rebuilt in March. If it helped, customers who joined from March on should stay longer. Compare the cohorts at the same age.

## Data

**`payments`**

| Column | Type | Description |
|---|---|---|
| `account` | str | Account |
| `month` | datetime64 | Month paid, January to June 2026 |
| `amount` | int | Amount (thousand VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(payments):
    ...
```

## Requirements

- The cohort of an account is the month of its **first** payment. `month_no` 0 is this month, 1 the next one, and so on.
- `paying` = accounts of the cohort that paid in this month. Someone who skipped a month and came back counts again when paying.
- `retention_pct` = paying / cohort size × 100, 1 decimal.
- Only show months that have already happened (up to June 2026). If a cohort has no payers in such a month, show 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort` | Month of the first payment |
| 2 | `month_no` | Age in months |
| 3 | `cohort_size` | Accounts at the start |
| 4 | `paying` | Accounts that paid |
| 5 | `retention_pct` | Retention |

**Sorting:** `cohort`, then `month_no`. **Row order is checked.**

## Example output on the sample data (10/20 rows)

| cohort | month_no | cohort_size | paying | retention_pct |
|---|---|---|---|---|
| 2026-01-01 | 0 | 18 | 18 | 100 |
| 2026-01-01 | 1 | 18 | 11 | 61.1 |
| 2026-01-01 | 2 | 18 | 10 | 55.6 |
| 2026-01-01 | 3 | 18 | 9 | 50 |
| 2026-01-01 | 4 | 18 | 8 | 44.4 |
| 2026-01-01 | 5 | 18 | 8 | 44.4 |
| 2026-02-01 | 0 | 14 | 14 | 100 |
| 2026-02-01 | 1 | 14 | 9 | 64.3 |
| 2026-02-01 | 2 | 14 | 8 | 57.1 |
| 2026-02-01 | 3 | 14 | 7 | 50 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
