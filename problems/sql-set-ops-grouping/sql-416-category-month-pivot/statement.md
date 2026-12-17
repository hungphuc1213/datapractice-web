# Category × Month Pivot

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`. Finance wants the first quarter of 2026 as a pivot table: one row per category, one column per month.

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

- Only sales **not returned**, dated in January-March 2026.
- Columns `jan`, `feb`, `mar`: revenue of the category in that month, **0** (not NULL) when it sold nothing that month.
- `q1_total`: the three months together.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | category |
| 2 | `jan` | January revenue |
| 3 | `feb` | February revenue |
| 4 | `mar` | March revenue |
| 5 | `q1_total` | January-March revenue |

**Sorting:** By `category` ascending.

## Example output on the sample data (5/5 rows)

| category | jan | feb | mar | q1_total |
|---|---|---|---|---|
| Accessories | 5250000 | 0 | 6750000 | 12000000 |
| Audio | 4000000 | 0 | 35750000 | 39750000 |
| Laptops | 0 | 22750000 | 17250000 | 40000000 |
| Phones | 27000000 | 14500000 | 22750000 | 64250000 |
| Wearables | 15000000 | 0 | 0 | 15000000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
