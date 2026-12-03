# LTV / CAC by Channel

> Course: **KPI Metrics** · Topic: **KPIs by Business Model** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at AdSpark, a fictional performance-marketing agency. The client wants to know which channel delivers the cheapest conversions and the best return on ad spend.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer |
| `channel` | TEXT | acquisition channel |
| `signup_date` | DATE | sign-up day |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `customer_id` | INTEGER | customer |
| `amount` | INTEGER | order value (VND) |
| `status` | TEXT | 'paid' or 'refunded' |

**`acquisition_spend`**

| Column | Type | Description |
|---|---|---|
| `channel` | TEXT | channel |
| `spend` | INTEGER | total acquisition spend (VND) |

## Requirements

- `customers` = customers acquired by the channel; `cac` = spend / customers (0 decimals).
- `ltv` = paid revenue of the channel's customers / customers (0 decimals): customers without any paid order count with 0.
- `ltv_cac` = ltv / cac (2 decimals, computed from the unrounded values); `decision` = 'invest' when ltv_cac >= 3, else 'review'.
- Only channels that acquired at least one customer.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `channel` | channel |
| 2 | `customers` | customers acquired |
| 3 | `cac` | acquisition cost per customer |
| 4 | `ltv` | paid revenue per customer |
| 5 | `ltv_cac` | LTV / CAC |
| 6 | `decision` | 'invest' or 'review' |

**Sorting:** By `ltv_cac` descending, then `channel` A→Z.

## Example output on the sample data (4/4 rows)

| channel | customers | cac | ltv | ltv_cac | decision |
|---|---|---|---|---|---|
| Google | 6 | 183333 | 698333 | 3.81 | invest |
| Referral | 5 | 220000 | 758000 | 3.45 | invest |
| TikTok | 5 | 400000 | 1288000 | 3.22 | invest |
| Facebook | 5 | 440000 | 500000 | 1.14 | review |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
