# Region × Category with ROLLUP

> Course: **Intermediate SQL** · Topic: **Set Operations & Advanced GROUP BY** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of `sales`; a returned sale keeps its row with `returned = true`.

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

- Only sales that were **not returned**.
- Revenue (sum of amount) per region and category, plus **one subtotal per region** and **one grand total**.
- Subtotal rows show `category = 'All categories'`; the grand total shows `region = 'All regions'` and `category = 'All categories'`. Use `GROUPING()` to tell a subtotal row from real data.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `region` | region or 'All regions' |
| 2 | `category` | category or 'All categories' |
| 3 | `revenue` | sum of amount |

**Sorting:** Regions A→Z with their categories A→Z and the region subtotal last; the grand total at the very end (`ORDER BY GROUPING(region), region, GROUPING(category), category`).

## Example output on the sample data (12/12 rows)

| region | category | revenue |
|---|---|---|
| Central | Laptops | 26000000 |
| Central | Phones | 29750000 |
| Central | All categories | 55750000 |
| North | Laptops | 14750000 |
| North | Phones | 8250000 |
| North | All categories | 23000000 |
| South | Accessories | 15000000 |
| South | Audio | 26250000 |
| South | Laptops | 11000000 |
| South | Phones | 40000000 |
| South | All categories | 92250000 |
| All regions | All categories | 171000000 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
