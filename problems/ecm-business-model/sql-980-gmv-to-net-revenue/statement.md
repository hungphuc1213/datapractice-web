# From GMV to Net Revenue

> Course: **E-commerce & Retail Analytics** · Topic: **How Online Retail Makes Money** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The marketing team celebrates GMV, while Finance only recognises what customers finally pay. The CEO wants both numbers side by side for each sales channel.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `channel` | TEXT | sales channel |
| `status` | TEXT | 'delivered', 'returned' or 'cancelled' |
| `gross_amount` | INTEGER | value at list price (VND) |
| `voucher` | INTEGER | voucher paid by Lumo Mart (VND) |

**`refunds`**

| Column | Type | Description |
|---|---|---|
| `refund_id` | INTEGER | refund |
| `order_id` | INTEGER | order refunded; one order can have several refunds |
| `amount` | INTEGER | amount refunded (VND) |

## Requirements

- `gmv` = `gross_amount` of **every** order placed, cancelled orders included.
- `net_revenue` = (`gross_amount` − `voucher`) of the orders that are **not cancelled**, minus **all** their refunds.
- `net_to_gmv_pct` = `net_revenue` / `gmv` × 100, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | sales channel |
| 2 | `gmv` | gross merchandise value |
| 3 | `net_revenue` | revenue kept |
| 4 | `net_to_gmv_pct` | % of GMV kept |

**Sorting:** By `gmv` descending, then `channel` A→Z.

## Example output on the sample data (3/3 rows)

| channel | gmv | net_revenue | net_to_gmv_pct |
|---|---|---|---|
| Website | 8890000 | 3880000 | 43.64 |
| App | 4880000 | 3010000 | 61.68 |
| Social | 4810000 | 4300000 | 89.4 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
