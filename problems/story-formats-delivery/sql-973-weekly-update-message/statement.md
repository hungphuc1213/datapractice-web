# Numbers for the Weekly Update

> Course: **Data Storytelling** · Topic: **Formats & Delivery** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at ZenPay, a fictional e-wallet. Every Monday you post a three-line KPI update in the team channel: this week vs last week, with an arrow per KPI. Build the numbers behind the message.

## Data

**`kpi_daily`**

| Column | Type | Description |
|---|---|---|
| `report_date` | DATE | day |
| `kpi` | TEXT | 'payments', 'new_users' or 'tpv_million' |
| `amount` | INTEGER | daily figure of the KPI |

## Requirements

- `this_week` = the last 7 days of the data (the latest `report_date` and the 6 days before it); `last_week` = the 7 days before those.
- `change_pct` = (this_week − last_week) / last_week × 100 (2 decimals).
- `trend` = 'up' when the change is ≥ 5 %, 'down' when it is ≤ −5 %, otherwise 'flat' (compare the unrounded change).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `kpi` | KPI |
| 2 | `this_week` | total of the last 7 days |
| 3 | `last_week` | total of the 7 days before |
| 4 | `change_pct` | % change |
| 5 | `trend` | 'up', 'down' or 'flat' |

**Sorting:** By `kpi` A→Z.

## Example output on the sample data (3/3 rows)

| kpi | this_week | last_week | change_pct | trend |
|---|---|---|---|---|
| new_users | 4557 | 4340 | 5 | up |
| payments | 67963 | 71540 | -5 | down |
| tpv_million | 25557 | 25340 | 0.86 | flat |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
