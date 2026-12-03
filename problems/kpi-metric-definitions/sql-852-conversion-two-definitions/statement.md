# Conversion Rate: per Session vs per User

> Course: **KPI Metrics** · Topic: **Defining Metrics Precisely** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`app_sessions`**

| Column | Type | Description |
|---|---|---|
| `session_id` | INTEGER | session |
| `user_id` | TEXT | user |
| `session_date` | DATE | day |
| `purchased` | BOOLEAN | a premium purchase happened in this session |

## Requirements

- Per day: `sessions`, `users` (distinct), `session_cr` = sessions with a purchase / sessions × 100.
- `user_cr` = users with at least one purchasing session that day / users that day × 100.
- Both rates rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `session_date` | day |
| 2 | `sessions` | sessions |
| 3 | `users` | distinct users |
| 4 | `session_cr` | conversion per session (%) |
| 5 | `user_cr` | conversion per user (%) |

**Sorting:** By `session_date` ascending.

## Example output on the sample data (3/3 rows)

| session_date | sessions | users | session_cr | user_cr |
|---|---|---|---|---|
| 2026-05-04 | 25 | 9 | 32 | 66.67 |
| 2026-05-05 | 18 | 8 | 22.22 | 50 |
| 2026-05-06 | 15 | 8 | 33.33 | 62.5 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
