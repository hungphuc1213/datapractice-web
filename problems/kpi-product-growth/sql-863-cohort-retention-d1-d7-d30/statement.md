# Retention D1 / D7 / D30 by Cohort

> Course: **KPI Metrics** · Topic: **Product & Growth Metrics** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`signups`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `signup_date` | DATE | sign-up day (day 0) |

**`activity`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `active_date` | DATE | day the user was active (one row per user and day) |

## Requirements

- Cohort = sign-up month (`DATE_TRUNC('month', signup_date)::date`).
- `dN` = % of the cohort active **exactly** on day N after sign-up (N = 1, 7, 30), 2 decimals.
- Every cohort appears, even when nobody came back.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort_month` | sign-up month |
| 2 | `users` | users in the cohort |
| 3 | `d1` | % active on day 1 |
| 4 | `d7` | % active on day 7 |
| 5 | `d30` | % active on day 30 |

**Sorting:** By `cohort_month` ascending.

## Example output on the sample data (2/2 rows)

| cohort_month | users | d1 | d7 | d30 |
|---|---|---|---|---|
| 2026-01-01 | 12 | 100 | 41.67 | 8.33 |
| 2026-02-01 | 6 | 50 | 66.67 | 33.33 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
