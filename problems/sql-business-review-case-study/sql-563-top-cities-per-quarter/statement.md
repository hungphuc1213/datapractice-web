# Top Two Cities per Quarter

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

- Revenue = delivered orders; the city is the customer's city.
- Per quarter (`quarter_start` = `DATE_TRUNC('quarter', order_date)::date`), rank the cities by revenue with **DENSE_RANK** (highest = 1) and keep ranks 1 and 2 (ties can return more than two cities).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `quarter_start` | first day of the quarter |
| 2 | `city` | city |
| 3 | `revenue` | delivered revenue |
| 4 | `city_rank` | DENSE_RANK within the quarter |

**Sorting:** By `quarter_start`, `city_rank`, then `city`.

## Example output on the sample data (4/4 rows)

| quarter_start | city | revenue | city_rank |
|---|---|---|---|
| 2025-10-01 | Ho Chi Minh City | 3650000 | 1 |
| 2025-10-01 | Ha Noi | 3425000 | 2 |
| 2026-01-01 | Da Nang | 9775000 | 1 |
| 2026-01-01 | Ho Chi Minh City | 2550000 | 2 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
