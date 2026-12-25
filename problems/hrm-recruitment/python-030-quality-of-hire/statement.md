# Quality of Hire, Judged Fairly

> Topic: **Recruitment Analytics** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Which source brings people who stay? Someone who joined five weeks ago has neither passed nor failed the six-month test. The report date is 30 June 2026.

## Data

**`hires`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee |
| `source` | str | Source |
| `start_date` | datetime64 | First day of work |
| `leave_date` | datetime64 | First day of absence, empty = still employed |

**`source_cost`**

| Column | Type | Description |
|---|---|---|
| `source` | str | Source |
| `cost` | int | Total cost (VND) |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(hires, source_cost):
    ...
```

## Requirements

- `judged` = hires who started at least 6 calendar months before 2026-06-30, also those who have already left.
- `stayed` = judged hires who were still employed 6 months after the start.
- `stay_rate_pct` = stayed / judged × 100, 1 decimal; `NaN` when nobody can be judged yet.
- `cost_per_hire` = cost / **all** hires, 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `source` | Source |
| 2 | `hires` | Hires |
| 3 | `judged` | Can be judged |
| 4 | `stayed` | Stayed 6 months |
| 5 | `stay_rate_pct` | Stay rate |
| 6 | `cost_per_hire` | Cost per hire |

**Sorting:** `source` A → Z. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| source | hires | judged | stayed | stay_rate_pct | cost_per_hire |
|---|---|---|---|---|---|
| Agency | 6 | 5 | 5 | 100 | 33333333 |
| Job site | 18 | 13 | 8 | 61.5 | 6055556 |
| Referral | 10 | 6 | 6 | 100 | 3000000 |
| University | 4 | 0 | 0 |  | 5000000 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
