# New vs Returning Revenue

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
- A customer is **new** in the month of their **first delivered order**, and **returning** in every later month.
- Per month (`month_start`): `new_customers`, `returning_customers` (distinct customers), `new_revenue`, `returning_revenue`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | first day of the month |
| 2 | `new_customers` | first-month customers |
| 3 | `returning_customers` | customers who bought in an earlier month |
| 4 | `new_revenue` | revenue of new customers |
| 5 | `returning_revenue` | revenue of returning customers |

**Sorting:** By `month_start` ascending.

## Example output on the sample data (6/6 rows)

| month_start | new_customers | returning_customers | new_revenue | returning_revenue |
|---|---|---|---|---|
| 2025-10-01 | 1 | 0 | 2175000 | 0 |
| 2025-11-01 | 1 | 0 | 3425000 | 0 |
| 2025-12-01 | 0 | 1 | 0 | 1475000 |
| 2026-01-01 | 3 | 1 | 5525000 | 725000 |
| 2026-02-01 | 1 | 1 | 3200000 | 2750000 |
| 2026-03-01 | 1 | 1 | 2200000 | 850000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
