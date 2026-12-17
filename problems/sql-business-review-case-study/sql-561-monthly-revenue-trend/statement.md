# Monthly Revenue Trend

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

- Revenue = sum of `amount` of **delivered** orders.
- Per month (`month_start`, DATE): `revenue`; `mom_pct` = (revenue − previous month's revenue) / previous month's revenue × 100, rounded to 1 decimal (NULL for the first month); `ytd_revenue` = running total **within the calendar year** (restarts in January).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | first day of the month |
| 2 | `revenue` | delivered revenue |
| 3 | `mom_pct` | % change vs previous month, 1 decimal |
| 4 | `ytd_revenue` | year-to-date revenue |

**Sorting:** By `month_start` ascending.

## Example output on the sample data (6/6 rows)

| month_start | revenue | mom_pct | ytd_revenue |
|---|---|---|---|
| 2025-10-01 | 2175000 | NULL | 2175000 |
| 2025-11-01 | 3425000 | 57.5 | 5600000 |
| 2025-12-01 | 1475000 | -56.9 | 7075000 |
| 2026-01-01 | 6250000 | 323.7 | 6250000 |
| 2026-02-01 | 5950000 | -4.8 | 12200000 |
| 2026-03-01 | 3050000 | -48.7 | 15250000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
