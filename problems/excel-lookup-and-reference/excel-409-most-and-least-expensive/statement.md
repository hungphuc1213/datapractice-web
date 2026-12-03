# Most and Least Expensive Products

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. The newsletter features the most and the least expensive products of the catalogue.

## Data

**Sheet `products`** — 10 products in rows 2-11 (discontinued products are no longer listed)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product_code` | text | Product code |
| B | `product_name` | text | Product name |
| C | `category` | text | Category |
| D | `unit_price` | number (2 decimals) | Price of one unit (USD) |

## Answer sheet

Fill the highlighted cells **A2:C2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `MAX` gives the highest **price**; its **position** comes from `MATCH(MAX(prices), prices, 0)`, and only then `INDEX` returns the name.
- INDEX on the names uses the same rows as the prices (`2:11`).
- `cheapest_product` uses **MIN**.

## Output

Answer table (range A1:C2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `top_product` | Name of the most expensive product |
| 2 | `top_price` | Its unit_price |
| 3 | `cheapest_product` | Name of the cheapest product |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| top_product | top_price | cheapest_product |
|---|---|---|
| Ergonomic Chair | 280.21 | Monitor Arm |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INDEX`, `MATCH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
