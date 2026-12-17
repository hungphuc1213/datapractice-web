# Pareto ABC Classes

> Course: **Intermediate SQL** · Topic: **Advanced Window Functions** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities. Purchasing classifies products with the Pareto (ABC) rule.

## Data

**`products`**

| Column | Type | Description |
|---|---|---|
| `product_id` | INTEGER | product id |
| `revenue` | INTEGER | revenue last quarter (VND) |

## Requirements

- Sort products by `revenue` descending, then `product_id` ascending.
- `cum_share`: running total of revenue in that order (**row by row**: products with equal revenue do not share a value) / total revenue × 100, rounded to 2 decimals.
- `abc_class`: `'A'` while cum_share ≤ 80, `'B'` while ≤ 95, otherwise `'C'` (use the unrounded share).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | product id |
| 2 | `revenue` | revenue |
| 3 | `cum_share` | running % of revenue, 2 decimals |
| 4 | `abc_class` | A / B / C |

**Sorting:** By `revenue` descending, then `product_id` ascending.

## Example output on the sample data (10/10 rows)

| product_id | revenue | cum_share | abc_class |
|---|---|---|---|
| 2 | 90000000 | 28.21 | A |
| 4 | 90000000 | 56.43 | A |
| 3 | 35000000 | 67.4 | A |
| 1 | 20000000 | 73.67 | A |
| 5 | 20000000 | 79.94 | A |
| 8 | 20000000 | 86.21 | B |
| 9 | 20000000 | 92.48 | B |
| 6 | 8000000 | 94.98 | B |
| 7 | 8000000 | 97.49 | C |
| 10 | 8000000 | 100 | C |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
