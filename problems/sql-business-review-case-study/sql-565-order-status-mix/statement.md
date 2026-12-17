# Order Status Mix by City

> Course: **Intermediate SQL** · Topic: **Case Study: E-commerce Business Review** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at NovaMart, a fictional online marketplace. Every month you prepare the business review for the leadership team from `customers` and `orders`.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer id |
| `city` | TEXT | city |
| `signup_date` | DATE | day the account was created |

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order id |
| `customer_id` | INTEGER | customer |
| `order_date` | DATE | order date |
| `status` | TEXT | 'delivered', 'cancelled' or 'returned' |
| `amount` | INTEGER | order value (VND) |

## Requirements

- All orders. Per city plus one `'All cities'` total row (`ROLLUP`):
- `orders`; `delivered_pct`, `cancelled_pct`, `returned_pct` = orders of that status / orders × 100, rounded to 1 decimal;
- `lost_revenue` = amount of cancelled + returned orders (0 when none).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city or 'All cities' |
| 2 | `orders` | orders |
| 3 | `delivered_pct` | % delivered |
| 4 | `cancelled_pct` | % cancelled |
| 5 | `returned_pct` | % returned |
| 6 | `lost_revenue` | amount of cancelled and returned orders |

**Sorting:** Cities A→Z, then the `'All cities'` row last.

## Example output on the sample data (5/5 rows)

| city | orders | delivered_pct | cancelled_pct | returned_pct | lost_revenue |
|---|---|---|---|---|---|
| Da Nang | 11 | 63.6 | 18.2 | 18.2 | 6700000 |
| Ha Noi | 6 | 50 | 33.3 | 16.7 | 4050000 |
| Hai Phong | 4 | 50 | 25 | 25 | 4000000 |
| Ho Chi Minh City | 6 | 66.7 | 33.3 | 0 | 850000 |
| All cities | 27 | 59.3 | 25.9 | 14.8 | 15600000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
