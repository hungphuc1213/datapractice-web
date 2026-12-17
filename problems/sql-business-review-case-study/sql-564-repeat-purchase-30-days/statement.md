# Repeat Purchase Within 30 Days

> Course: **Intermediate SQL** · Topic: **Case Study: E-commerce Business Review** · Difficulty: **hard** · Dialect: **PostgreSQL**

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

- Only **delivered** orders.
- For each customer with at least one delivered order: their first order date, and whether they placed **another delivered order within 30 days after it** (order_date − first_date between 1 and 30; a second order on the same day does not count).
- Per city: `first_buyers` (customers), `repeaters` (those who repeated), `repeat_rate` = repeaters / first_buyers × 100, rounded to 1 decimal.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | city |
| 2 | `first_buyers` | customers with a delivered order |
| 3 | `repeaters` | bought again within 30 days |
| 4 | `repeat_rate` | % repeaters, 1 decimal |

**Sorting:** By `city` ascending.

## Example output on the sample data (4/4 rows)

| city | first_buyers | repeaters | repeat_rate |
|---|---|---|---|
| Da Nang | 3 | 2 | 66.7 |
| Ha Noi | 1 | 1 | 100 |
| Hai Phong | 1 | 1 | 100 |
| Ho Chi Minh City | 2 | 0 | 0 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
