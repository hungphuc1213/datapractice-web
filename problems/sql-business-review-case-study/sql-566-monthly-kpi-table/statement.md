# Monthly KPI Table

> Course: **Intermediate SQL** · Topic: **Case Study: E-commerce Business Review** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at NovaMart, a fictional online marketplace. Every month you prepare the business review for the leadership team from `customers` and `orders`. The first page of the review is a KPI table with one row per month.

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

- `orders`: all orders placed in the month (any status); `delivered`: delivered orders; `revenue`: amount of delivered orders.
- `aov` = revenue / delivered, rounded to 0. `buyers`: distinct customers with a delivered order in the month.
- `new_signups`: customers whose `signup_date` falls in the month (0 when none).
- `revenue_mom_pct`: revenue change vs the previous month in %, rounded to 1 decimal (NULL for the first month).
- Months = the months that have at least one order.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month_start` | first day of the month |
| 2 | `orders` | all orders |
| 3 | `delivered` | delivered orders |
| 4 | `revenue` | delivered revenue |
| 5 | `aov` | revenue / delivered, 0 decimals |
| 6 | `buyers` | distinct buyers |
| 7 | `new_signups` | sign-ups in the month |
| 8 | `revenue_mom_pct` | % vs previous month, 1 decimal |

**Sorting:** By `month_start` ascending.

## Example output on the sample data (6/6 rows)

| month_start | orders | delivered | revenue | aov | buyers | new_signups | revenue_mom_pct |
|---|---|---|---|---|---|---|---|
| 2025-10-01 | 5 | 1 | 2175000 | 2175000 | 1 | 2 | NULL |
| 2025-11-01 | 4 | 2 | 3425000 | 1712500 | 1 | 0 | 57.5 |
| 2025-12-01 | 2 | 1 | 1475000 | 1475000 | 1 | 0 | -56.9 |
| 2026-01-01 | 6 | 5 | 6250000 | 1250000 | 4 | 3 | 323.7 |
| 2026-02-01 | 5 | 4 | 5950000 | 1487500 | 2 | 0 | -4.8 |
| 2026-03-01 | 5 | 3 | 3050000 | 1016667 | 2 | 0 | -48.7 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
