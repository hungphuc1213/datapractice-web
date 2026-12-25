# When Do People Resign?

> Topic: **Workforce and Turnover** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Departures in the first months point to recruitment and onboarding, late ones to missing careers. Sort the resignations by tenure.

## Data

**`leavers`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee |
| `hire_date` | datetime64 | First day of work |
| `leave_date` | datetime64 | First day of absence |
| `reason` | str | `resigned` or `dismissed` |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(leavers):
    ...
```

## Requirements

- Use `resigned` only.
- Groups by **calendar** time: left before 6 months were complete, before 1 year, before 3 years, later. Exactly 6 months already belongs to the second group.
- Always return the four rows `1. under 6 months`, `2. 6 to 12 months`, `3. 1 to 3 years`, `4. 3 years and more`, with 0 where nobody belongs.
- `share_pct` = share of all resignations, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `tenure` | Tenure group |
| 2 | `leavers` | Resignations |
| 3 | `share_pct` | Share |

**Sorting:** `tenure`. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| tenure | leavers | share_pct |
|---|---|---|
| 1. under 6 months | 11 | 33.3 |
| 2. 6 to 12 months | 9 | 27.3 |
| 3. 1 to 3 years | 9 | 27.3 |
| 4. 3 years and more | 4 | 12.1 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
