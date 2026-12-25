# Absence Rate in Working Days

> Course: **HR & People Analytics** · Topic: **Engagement & Attrition** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a People Analyst at **Orion Tech**, a (fictional) software company. Absences are stored as periods. Some began in May, some end in July, and many include a weekend. Calculate the sick rate of June 2026.

## Data

**`employees`**

| Column | Type | Description |
|---|---|---|
| `employee_id` | INTEGER | employee code |
| `department` | TEXT | department |

**`absences`**

| Column | Type | Description |
|---|---|---|
| `absence_id` | INTEGER | period |
| `employee_id` | INTEGER | employee |
| `start_date` | DATE | first day |
| `end_date` | DATE | last day (included) |
| `kind` | TEXT | 'sick' or 'holiday' |

## Requirements

- Count only `sick` days from Monday to Friday between 2026-06-01 and 2026-06-30 (22 working days; no public holiday).
- If two periods of a person overlap, a day counts **once**.
- `absence_rate_pct` = absent days / (employees × 22) × 100, 2 decimals. All employees count, also those without absence.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `department` | department |
| 2 | `employees` | employees |
| 3 | `persons_absent` | persons with a sick day in June |
| 4 | `absent_days` | sick working days |
| 5 | `absence_rate_pct` | absence rate |

**Sorting:** By `department` A→Z.

## Example output on the sample data (3/3 rows)

| department | employees | persons_absent | absent_days | absence_rate_pct |
|---|---|---|---|---|
| Engineering | 7 | 4 | 31 | 20.13 |
| Sales | 6 | 1 | 10 | 7.58 |
| Support | 3 | 0 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
