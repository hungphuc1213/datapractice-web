# Pick the Points to Annotate

> Course: **Data Storytelling** · Topic: **Visual Storytelling** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FitNow, a fictional fitness app. You are making a line chart of daily sign-ups for the marketing team and want to annotate only three points: the peak, the trough and the latest day.

## Data

**`daily_signups`**

| Column | Type | Description |
|---|---|---|
| `signup_date` | DATE | day |
| `signups` | INTEGER | new sign-ups that day |

## Requirements

- Return exactly three rows, `marker` = 'peak' (most sign-ups), 'trough' (fewest) and 'latest' (last day).
- On a tie for peak or trough, take the **earliest** day.
- `vs_avg_pct` = (signups − average daily signups) / average × 100 (2 decimals), the average taken over all days.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `marker` | 'peak', 'trough' or 'latest' |
| 2 | `signup_date` | day |
| 3 | `signups` | sign-ups that day |
| 4 | `vs_avg_pct` | % above (+) or below (−) the daily average |

**Sorting:** By `signup_date` ascending.

## Example output on the sample data (3/3 rows)

| marker | signup_date | signups | vs_avg_pct |
|---|---|---|---|
| peak | 2026-10-05 | 227 | 44.84 |
| trough | 2026-10-18 | 80 | -48.96 |
| latest | 2026-10-22 | 177 | 12.94 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
