# DAU, MAU and Stickiness

> Course: **KPI Metrics** · Topic: **Product & Growth Metrics** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "the same" metric; your job is to compute both definitions side by side.

## Data

**`events`**

| Column | Type | Description |
|---|---|---|
| `user_id` | TEXT | user |
| `event_date` | DATE | day of the event |
| `event_name` | TEXT | event type (several events per user and day are possible) |

## Requirements

- Per calendar month (`DATE_TRUNC('month', event_date)::date`).
- `avg_dau` = average over the days **that have events** of the distinct users of each day (2 decimals).
- `mau` = distinct users in the month.
- `stickiness` = avg_dau / mau × 100 (2 decimals, from the unrounded avg_dau).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | first day of the month |
| 2 | `avg_dau` | average daily active users |
| 3 | `mau` | monthly active users |
| 4 | `stickiness` | DAU / MAU (%) |

**Sorting:** By `month` ascending.

## Example output on the sample data (2/2 rows)

| month | avg_dau | mau | stickiness |
|---|---|---|---|
| 2026-03-01 | 1.89 | 9 | 21.03 |
| 2026-04-01 | 2.22 | 11 | 20.2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
