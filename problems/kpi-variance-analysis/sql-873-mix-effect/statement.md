# Mix Effect: Overall Rate Falls while Every Segment Rises

> Course: **KPI Metrics** · Topic: **Explaining KPI Changes** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ShopNest, a fictional online marketplace. Every morning the commercial team reviews yesterday's headline e-commerce KPIs.

## Data

**`weekly_traffic`**

| Column | Type | Description |
|---|---|---|
| `week` | DATE | Monday of the week |
| `device` | TEXT | 'mobile' or 'desktop' |
| `sessions` | INTEGER | sessions |
| `orders` | INTEGER | orders |

## Requirements

- One row per week and device, **plus** one row per week with device = `'ALL'` for the total.
- `conversion_rate` = orders / sessions × 100 (2 decimals); for `'ALL'` use total orders / total sessions.
- `session_share` = sessions of the row / sessions of the week × 100 (2 decimals; 100 for `'ALL'`).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `week` | week |
| 2 | `device` | device or 'ALL' |
| 3 | `sessions` | sessions |
| 4 | `orders` | orders |
| 5 | `conversion_rate` | orders per 100 sessions |
| 6 | `session_share` | % of the week's sessions |

**Sorting:** By `week`, then `device` A→Z ('ALL' sorts first).

## Example output on the sample data (6/6 rows)

| week | device | sessions | orders | conversion_rate | session_share |
|---|---|---|---|---|---|
| 2026-06-01 | ALL | 833 | 30 | 3.6 | 100 |
| 2026-06-01 | desktop | 493 | 25 | 5.07 | 59.18 |
| 2026-06-01 | mobile | 340 | 5 | 1.47 | 40.82 |
| 2026-06-08 | ALL | 1277 | 41 | 3.21 | 100 |
| 2026-06-08 | desktop | 474 | 27 | 5.7 | 37.12 |
| 2026-06-08 | mobile | 803 | 14 | 1.74 | 62.88 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
