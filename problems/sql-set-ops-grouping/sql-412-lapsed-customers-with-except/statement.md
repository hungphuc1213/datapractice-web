# Lapsed Customers with EXCEPT

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`. A customer who bought in 2025 but has not bought anything in 2026 is called **lapsed**.

## Data

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sale_id` | INTEGER | sale id |
| `sale_date` | DATE | date of the sale |
| `customer_id` | INTEGER | customer |
| `region` | TEXT | 'North', 'Central' or 'South' |
| `channel` | TEXT | 'online' or 'store' |
| `category` | TEXT | product category |
| `amount` | INTEGER | sale value (VND) |
| `returned` | BOOLEAN | true when the goods were returned |

## Requirements

- Only sales that were **not returned** count as buying.
- Return the customers with a non-returned sale in 2025 and **no** non-returned sale in 2026, once each.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | customer id |

**Sorting:** By `customer_id` ascending.

## Example output on the sample data (2/2 rows)

| customer_id |
|---|
| 3 |
| 7 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
