# Spend Quartiles with NTILE

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. Customers are split into four equal-size spend groups for a loyalty campaign.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer id |
| `spend_90d` | INTEGER | spend over the last 90 days (VND) |

## Requirements

- `quartile`: `NTILE(4)` over customers ordered by `spend_90d` **descending** then `customer_id` ascending: 1 = biggest spenders. When the count is not divisible by 4 the first groups get one extra customer.
- `tier`: 1 → `'Gold'`, 2 → `'Silver'`, 3 → `'Bronze'`, 4 → `'Basic'`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |
| 2 | `spend_90d` | spend |
| 3 | `quartile` | 1-4 |
| 4 | `tier` | Gold / Silver / Bronze / Basic |

**Sorting:** By `quartile`, `spend_90d` descending, then `customer_id`.

## Example output on the sample data (11/11 rows)

| customer_id | spend_90d | quartile | tier |
|---|---|---|---|
| 9 | 2450000 | 1 | Gold |
| 4 | 2100000 | 1 | Gold |
| 3 | 1850000 | 1 | Gold |
| 8 | 1750000 | 2 | Silver |
| 6 | 1300000 | 2 | Silver |
| 1 | 1100000 | 2 | Silver |
| 11 | 1100000 | 3 | Bronze |
| 5 | 1000000 | 3 | Bronze |
| 10 | 850000 | 3 | Bronze |
| 7 | 800000 | 4 | Basic |
| 2 | 700000 | 4 | Basic |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
