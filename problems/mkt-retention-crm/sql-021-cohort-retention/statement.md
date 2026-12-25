# Cohort Retention from Raw Orders

> Course: **Marketing & Growth Analytics** · Topic: **Retention & CRM** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop. The March voucher brought many new customers. Did they come back? Build the retention table from the orders of January to April.

## Data

**`orders`**

| Column | Type | Description |
|---|---|---|
| `order_id` | INTEGER | order |
| `customer_id` | INTEGER | customer |
| `order_date` | DATE | order date, January to April 2026 |

## Requirements

- `cohort` = month of the customer's **first** order, as `YYYY-MM`.
- `month_no` = calendar months after the cohort month (0 = the same month).
- `customers` counts each customer once per month. `retention_pct` = customers / customers of the cohort in month 0 × 100, 1 decimal.
- Months without any returning customer get no row.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `cohort` | month of the first order |
| 2 | `month_no` | months later |
| 3 | `customers` | active customers |
| 4 | `retention_pct` | share of the cohort |

**Sorting:** By `cohort`, then `month_no`.

## Example output on the sample data (9/9 rows)

| cohort | month_no | customers | retention_pct |
|---|---|---|---|
| 2026-01 | 0 | 13 | 100 |
| 2026-01 | 1 | 7 | 53.8 |
| 2026-01 | 2 | 10 | 76.9 |
| 2026-01 | 3 | 5 | 38.5 |
| 2026-02 | 0 | 13 | 100 |
| 2026-02 | 1 | 6 | 46.2 |
| 2026-02 | 2 | 8 | 61.5 |
| 2026-03 | 0 | 25 | 100 |
| 2026-03 | 1 | 4 | 16 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
