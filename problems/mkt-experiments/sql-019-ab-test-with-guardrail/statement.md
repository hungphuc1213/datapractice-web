# A/B Test Result with a Guardrail

> Course: **Marketing & Growth Analytics** · Topic: **Marketing Experiments** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. Two experiments are finished. Report the primary metric (conversion) and the guardrail (refunds) in the same table.

## Data

**`visitors`**

| Column | Type | Description |
|---|---|---|
| `visitor_id` | INTEGER | visitor |
| `experiment` | TEXT | experiment |
| `variant` | TEXT | 'A' or 'B' |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `visitor_id` | INTEGER | visitor; some place two orders |
| `amount` | INTEGER | order value (VND) |
| `refunded` | INTEGER | 1 = refunded |

## Requirements

- `cvr_pct` = visitors with at least one order / **all** visitors × 100, 2 decimals. A refunded order still counts here.
- `refund_rate_pct` = refunded orders / orders × 100, 2 decimals.
- `kept_revenue_per_visitor` = amount of the orders **not** refunded / all visitors, 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `experiment` | experiment |
| 2 | `variant` | variant |
| 3 | `visitors` | visitors |
| 4 | `buyers` | visitors with an order |
| 5 | `cvr_pct` | conversion |
| 6 | `refund_rate_pct` | guardrail |
| 7 | `kept_revenue_per_visitor` | revenue kept per visitor |

**Sorting:** By `experiment`, then `variant`.

## Example output on the sample data (4/4 rows)

| experiment | variant | visitors | buyers | cvr_pct | refund_rate_pct | kept_revenue_per_visitor |
|---|---|---|---|---|---|---|
| Bundle offer | A | 44 | 11 | 25 | 7.69 | 97727 |
| Bundle offer | B | 60 | 16 | 26.67 | 33.33 | 101167 |
| Short form | A | 60 | 14 | 23.33 | 9.52 | 101833 |
| Short form | B | 57 | 17 | 29.82 | 52.38 | 68070 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
