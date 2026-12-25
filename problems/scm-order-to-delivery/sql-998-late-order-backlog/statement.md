# Ageing of the Late Backlog

> Course: **Supply Chain & Logistics Analytics** · Topic: **From Order to Delivery** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. It is the evening of 30 June 2026. The operations manager wants to see the parcels still on the road, and how late they already are.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `hub` | TEXT | hub |
| `promised_date` | DATE | delivery day promised to the customer |
| `status` | TEXT | 'in_transit', 'delivered' or 'cancelled' |

## Requirements

- Only `in_transit` orders are open.
- Days late = 30 June 2026 − `promised_date`. An order promised for 30 June is **not late** yet.
- Buckets: not late (≤ 0), 1 to 3 days, more than 3 days. `late_pct` = late / open × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `hub` | hub |
| 2 | `open_orders` | orders on the road |
| 3 | `not_late` | still in time |
| 4 | `late_1_3` | 1 to 3 days late |
| 5 | `late_over_3` | more than 3 days late |
| 6 | `late_pct` | % late |

**Sorting:** By `late_pct` descending, then `hub` A→Z.

## Example output on the sample data (3/3 rows)

| hub | open_orders | not_late | late_1_3 | late_over_3 | late_pct |
|---|---|---|---|---|---|
| Hub North | 9 | 1 | 1 | 7 | 88.89 |
| Hub East | 11 | 3 | 0 | 8 | 72.73 |
| Hub South | 11 | 6 | 1 | 4 | 45.45 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
