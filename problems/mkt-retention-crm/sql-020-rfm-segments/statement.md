# RFM Segments for the CRM Team

> Course: **Marketing & Growth Analytics** · Topic: **Retention & CRM** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The CRM team wants to write to different customers in different ways. Give each one a segment, as of 30 June 2026.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `customer_id` | INTEGER | customer |
| `order_date` | DATE | order date; a few are after 30 June |
| `amount` | INTEGER | order value (VND) |
| `status` | TEXT | 'completed' or 'cancelled' |

## Requirements

- Use `completed` orders up to and including 2026-06-30.
- `recency_days` = days between the last such order and 2026-06-30.
- `segment`: up to 90 days and at least 5 orders → `Champion`; up to 90 days → `Active`; at least 5 orders → `At risk`; everybody else → `Lost`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer |
| 2 | `recency_days` | days since the last order |
| 3 | `frequency` | orders |
| 4 | `monetary` | total amount |
| 5 | `segment` | segment |

**Sorting:** By `customer_id`.

## Example output on the sample data (15/20 rows)

| customer_id | recency_days | frequency | monetary | segment |
|---|---|---|---|---|
| 1 | 50 | 2 | 590000 | Active |
| 2 | 35 | 6 | 2700000 | Champion |
| 3 | 171 | 5 | 2480000 | At risk |
| 4 | 154 | 6 | 2550000 | At risk |
| 5 | 1 | 1 | 550000 | Active |
| 6 | 33 | 2 | 900000 | Active |
| 7 | 90 | 5 | 1860000 | Champion |
| 8 | 296 | 2 | 1110000 | Lost |
| 9 | 6 | 3 | 1700000 | Active |
| 10 | 90 | 5 | 2830000 | Champion |
| 11 | 27 | 5 | 2360000 | Champion |
| 12 | 98 | 1 | 740000 | Lost |
| 13 | 182 | 1 | 230000 | Lost |
| 14 | 176 | 3 | 1780000 | Lost |
| 15 | 18 | 5 | 2680000 | Champion |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
