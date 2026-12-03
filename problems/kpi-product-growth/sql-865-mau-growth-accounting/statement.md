# MAU = New + Retained + Resurrected

> Course: **KPI Metrics** · Topic: **Product & Growth Metrics** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`monthly_active`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `month` | DATE | first day of a month in which the user was active |

## Requirements

- For every month except the first month of the data: `mau` = active users.
- `new_users` = active for the first time ever; `retained` = also active in the previous month; `resurrected` = active before, but not in the previous month.
- `churned` = active in the previous month but not this month.
- Check: mau = new_users + retained + resurrected.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | month |
| 2 | `mau` | monthly active users |
| 3 | `new_users` | first-time users |
| 4 | `retained` | active last month too |
| 5 | `resurrected` | came back after a gap |
| 6 | `churned` | active last month, not this month |

**Sorting:** By `month` ascending.

## Example output on the sample data (4/4 rows)

| month | mau | new_users | retained | resurrected | churned |
|---|---|---|---|---|---|
| 2026-02-01 | 6 | 3 | 3 | 0 | 4 |
| 2026-03-01 | 13 | 5 | 5 | 3 | 1 |
| 2026-04-01 | 13 | 5 | 8 | 0 | 5 |
| 2026-05-01 | 10 | 0 | 5 | 5 | 8 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
