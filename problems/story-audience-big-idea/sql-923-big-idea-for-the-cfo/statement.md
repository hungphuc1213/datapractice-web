# One Big Idea for the CFO

> Course: **Data Storytelling** · Topic: **Audience & Big Idea** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Mango Shop, a fictional fashion retailer that sells on its website, its app and two marketplaces. The CFO has five minutes and wants one big idea: where is revenue really coming from, and where is it leaking?

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `order_date` | DATE | order date |
| `channel` | TEXT | sales channel |
| `amount` | BIGINT | order value (VND) |
| `is_refunded` | BOOLEAN | the order was refunded |

## Requirements

- Per `channel`: `orders` (all orders), `net_revenue` = total `amount` of orders that were **not** refunded.
- `net_share` = channel net revenue / net revenue of all channels × 100 (2 decimals).
- `refund_rate` = refunded orders / all orders of the channel × 100, counted in **orders**, not in money (2 decimals).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | sales channel |
| 2 | `orders` | all orders |
| 3 | `net_revenue` | revenue without refunded orders |
| 4 | `net_share` | % of all net revenue |
| 5 | `refund_rate` | % of orders refunded |

**Sorting:** By `net_revenue` descending, then `channel` A→Z.

## Example output on the sample data (4/4 rows)

| channel | orders | net_revenue | net_share | refund_rate |
|---|---|---|---|---|
| Marketplace B | 18 | 11840000 | 43.1 | 5.56 |
| App | 17 | 9370000 | 34.11 | 11.76 |
| Marketplace A | 7 | 3710000 | 13.51 | 14.29 |
| Website | 8 | 2550000 | 9.28 | 50 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
