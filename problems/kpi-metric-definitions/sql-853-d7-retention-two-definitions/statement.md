# D7 Retention: Exact Day vs Within 7 Days

> Course: **KPI Metrics** · Topic: **Defining Metrics Precisely** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`installs`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `install_date` | DATE | install day (day 0) |

**`activity`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `active_date` | DATE | a day the user opened the app (one row per user and day) |

## Requirements

- Per install day: `installs` = users who installed that day.
- `d7_exact` = % of them active exactly on day 7 (`active_date = install_date + 7`).
- `d7_within` = % of them active on at least one day from day 1 to day 7 (day 0 does not count).
- Rates rounded to 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `install_date` | install day |
| 2 | `installs` | users installed |
| 3 | `d7_exact` | % active on day 7 |
| 4 | `d7_within` | % active on days 1-7 |

**Sorting:** By `install_date` ascending.

## Example output on the sample data (3/3 rows)

| install_date | installs | d7_exact | d7_within |
|---|---|---|---|
| 2026-02-02 | 6 | 66.67 | 100 |
| 2026-02-03 | 4 | 25 | 50 |
| 2026-02-04 | 4 | 25 | 25 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
