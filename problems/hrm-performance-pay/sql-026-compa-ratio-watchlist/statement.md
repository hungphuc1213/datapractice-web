# Who Is Paid Too Little for the Job?

> Course: **HR & People Analytics** · Topic: **Performance & Pay** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Before the salary round, HR needs the list of employees who sit low in the range of their level.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | INTEGER | employee code |
| `department` | TEXT | department |
| `level` | TEXT | level |
| `salary` | INTEGER | monthly salary (VND) |

**`salary_ranges`**

| Column | Type | Description |
|---|---|---|
| `level` | TEXT | level |
| `min_salary` | INTEGER | minimum |
| `midpoint` | INTEGER | midpoint |
| `max_salary` | INTEGER | maximum |

## Requirements

- Keep employees with a compa-ratio (salary / midpoint, unrounded) **below 0.9**, or a salary below the minimum of the range.
- `compa_ratio` with 2 decimals. `range_position_pct` = (salary − minimum) / (maximum − minimum) × 100, 1 decimal. It is negative below the minimum.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `employee_id` | employee code |
| 2 | `level` | level |
| 3 | `salary` | salary |
| 4 | `compa_ratio` | salary / midpoint |
| 5 | `range_position_pct` | position in the range |

**Sorting:** By `compa_ratio`, then `employee_id`.

## Example output on the sample data (11/11 rows)

| employee_id | level | salary | compa_ratio | range_position_pct |
|---|---|---|---|---|
| 16 | Junior | 12700000 | 0.67 | -13 |
| 20 | Junior | 14200000 | 0.75 | 2 |
| 23 | Lead | 38500000 | 0.77 | -7.5 |
| 8 | Junior | 14900000 | 0.78 | 9 |
| 22 | Senior | 28500000 | 0.81 | 3.6 |
| 14 | Senior | 28600000 | 0.82 | 4.3 |
| 2 | Senior | 29500000 | 0.84 | 10.7 |
| 4 | Junior | 16000000 | 0.84 | 20 |
| 11 | Lead | 42100000 | 0.84 | 10.5 |
| 10 | Senior | 30800000 | 0.88 | 20 |
| 17 | Analyst | 22100000 | 0.88 | 21 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
