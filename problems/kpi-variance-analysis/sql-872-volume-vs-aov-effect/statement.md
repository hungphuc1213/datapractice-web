# Revenue Change: Volume Effect vs AOV Effect

> Course: **KPI Metrics** · Topic: **Explaining KPI Changes** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at Bếp Nhà, a fictional grocery chain with stores in several regions. Management wants to understand why this month's numbers moved.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `order_date` | DATE | day |
| `amount` | INTEGER | order value (VND) |
| `status` | TEXT | 'completed' or 'cancelled' |

## Requirements

- Completed orders only, per month: orders, revenue, AOV = revenue / orders.
- For every month except the first: `revenue_change` = revenue - previous revenue;
- `volume_effect` = (orders - previous orders) × previous AOV; `aov_effect` = (AOV - previous AOV) × orders.
- The two effects add up to the change. Round the effects to 0 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `month` | first day of the month |
| 2 | `orders` | completed orders |
| 3 | `revenue` | revenue |
| 4 | `revenue_change` | change vs previous month |
| 5 | `volume_effect` | part explained by the number of orders |
| 6 | `aov_effect` | part explained by the order value |

**Sorting:** By `month` ascending.

## Example output on the sample data (2/2 rows)

| month | orders | revenue | revenue_change | volume_effect | aov_effect |
|---|---|---|---|---|---|
| 2026-05-01 | 20 | 9020000 | 3140000 | 2520000 | 620000 |
| 2026-06-01 | 24 | 8490000 | -530000 | 1804000 | -2334000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
