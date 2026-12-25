# Headcount and FTE on 31 December

> Course: **HR & People Analytics** · Topic: **Workforce & Turnover** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. The annual report needs the staff as it was on 31 December 2025, not as it is today.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | INTEGER | employee |
| `department` | TEXT | department |
| `hire_date` | DATE | first day of work |
| `leave_date` | DATE | first day of absence, NULL = still employed |
| `workload_pct` | INTEGER | contract, 100 = full time |

## Requirements

- Count employees present on 2025-12-31: hired on or before that day, and not yet gone. `leave_date` is the **first day of absence**.
- `fte` = sum of `workload_pct` / 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department |
| 2 | `headcount` | people |
| 3 | `fte` | full-time equivalents |

**Sorting:** By `department` A→Z.

## Example output on the sample data (4/4 rows)

| department | headcount | fte |
|---|---|---|
| Engineering | 5 | 3 |
| Finance | 6 | 5.5 |
| Sales | 6 | 4.8 |
| Support | 6 | 6 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
