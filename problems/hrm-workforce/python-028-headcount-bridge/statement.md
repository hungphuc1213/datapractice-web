# The Headcount Bridge, Month by Month

> Topic: **Workforce and Turnover** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Finance asks why the headcount moved. Build a table for January to June 2026 in which each month closes exactly where the next one opens.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | int | Employee |
| `hire_date` | datetime64 | First day of work |
| `leave_date` | datetime64 | First day of absence, empty = still employed |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(employees):
    ...
```

## Requirements

- Present on a day = hired on or before it, and `leave_date` empty or **later** than the day.
- `opening` = present on the last day of the previous month, `closing` = present on the last day of the month.
- `joined` = hired within the month.
- `left` = opening + joined − closing.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | `YYYY-MM` |
| 2 | `opening` | Headcount at the start |
| 3 | `joined` | Joined |
| 4 | `left` | Left |
| 5 | `closing` | Headcount at the end |

**Sorting:** `month` ascending. **Row order is checked.**

## Example output on the sample data (6/6 rows)

| month | opening | joined | left | closing |
|---|---|---|---|---|
| 2026-01 | 17 | 3 | 1 | 19 |
| 2026-02 | 19 | 4 | 0 | 23 |
| 2026-03 | 23 | 1 | 1 | 23 |
| 2026-04 | 23 | 2 | 1 | 24 |
| 2026-05 | 24 | 3 | 2 | 25 |
| 2026-06 | 25 | 4 | 2 | 27 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
