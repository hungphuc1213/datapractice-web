# Turnover by Department

> Course: **HR & People Analytics** · Topic: **Workforce & Turnover** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The management wants the turnover of 2025 for each department, and how much of it was the employees' own decision.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | INTEGER | employee |
| `department` | TEXT | department |
| `hire_date` | DATE | first day of work |
| `leave_date` | DATE | first day of absence, NULL = still employed |
| `reason` | TEXT | 'resigned', 'dismissed' or 'contract ended'; NULL = still employed |

## Requirements

- `hc_start` = present on 2025-01-01, `hc_end` = present on 2025-12-31 (`leave_date` is the first day of absence).
- `leavers` = `leave_date` from 2025-01-02 to 2025-12-31. (Someone with `leave_date` 1 January is not part of `hc_start`.)
- `turnover_pct` = leavers / average of `hc_start` and `hc_end` × 100, 1 decimal. `voluntary_pct` = the same with `resigned` only.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department |
| 2 | `hc_start` | headcount 1 January |
| 3 | `hc_end` | headcount 31 December |
| 4 | `leavers` | departures |
| 5 | `turnover_pct` | turnover |
| 6 | `voluntary_pct` | voluntary turnover |

**Sorting:** By `department` A→Z.

## Example output on the sample data (4/4 rows)

| department | hc_start | hc_end | leavers | turnover_pct | voluntary_pct |
|---|---|---|---|---|---|
| Engineering | 9 | 8 | 2 | 23.5 | 11.8 |
| Finance | 8 | 11 | 2 | 21.1 | 0 |
| Sales | 10 | 11 | 3 | 28.6 | 9.5 |
| Support | 7 | 9 | 2 | 25 | 12.5 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
