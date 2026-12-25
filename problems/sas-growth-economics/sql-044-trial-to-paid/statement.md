# From Trial to Paid

> Course: **SaaS & Product Analytics** · Topic: **Growth Economics & Pricing** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription. Everyone can try Nodara for 14 days. Marketing says conversion collapsed in late June. Check whether the latest trials are simply not finished.

## Data

**`trials`**

| Column | Type | Description |
|---|---|---|
| `trial_id` | INTEGER | trial |
| `source` | TEXT | where the trial came from |
| `started_on` | DATE | first day |
| `converted_on` | DATE | day of the first payment, NULL when there is none |

## Requirements

- As of 2026-06-30. Only finished trials count: `started_on` + 14 days is on or before that day.
- `conversion_pct` = converted / finished trials × 100, 1 decimal.
- `avg_days_to_convert` = average days from start to payment among converted trials, 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `source` | source |
| 2 | `finished_trials` | finished trials |
| 3 | `converted` | trials that became paid |
| 4 | `conversion_pct` | trial-to-paid rate |
| 5 | `avg_days_to_convert` | average days until payment |

**Sorting:** By `conversion_pct` from high to low, then `source`.

## Example output on the sample data (3/3 rows)

| source | finished_trials | converted | conversion_pct | avg_days_to_convert |
|---|---|---|---|---|
| Partner | 12 | 8 | 66.7 | 5 |
| Webinar | 10 | 4 | 40 | 4.3 |
| Ads | 26 | 6 | 23.1 | 8.8 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
