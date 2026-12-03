# Unit Margin per Product

> Topic: **Excel Essentials & Cell References** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. The owner wants to see, product by product, how much each unit earns before costs like rent.

## Data

**Sheet `products`** — 10 products in rows 2-11 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product_id` | number (integer) | Product ID |
| B | `product_name` | text | Product name |
| C | `category` | text | Category |
| D | `unit_cost` | number (2 decimals) | Purchase cost of one unit (USD) |
| E | `unit_price` | number (2 decimals) | Selling price of one unit (USD, before VAT) |
| F | `stock_qty` | number (integer) | Units in the warehouse (0 = out of stock) |

## Answer sheet

Fill the highlighted cells **A2:B11** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).

## Requirements

- `product_id` comes from the **same row** of `products`: Answer row 2 shows `products!A2`, row 3 shows `products!A3`, and so on.
- `unit_margin` = `unit_price` − `unit_cost` (price minus cost, so a profitable product is positive).
- Write the formulas in row 2 and **fill them down** to row 11 with **relative** references, so every row uses its own product.

## Output

Answer table (range A1:B11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | `product_id` of the same row of `products` |
| 2 | `unit_margin` | `unit_price` − `unit_cost` of that product |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| product_id | unit_margin |
|---|---|
| 610 | 75.22 |
| 611 | 59.19 |
| 614 | 92.19 |
| 615 | 106.9 |
| 618 | 128.7 |
| 619 | 6.88 |
| 622 | 87.37 |
| 623 | 62.74 |
| 626 | 120.92 |
| 627 | 68.35 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
