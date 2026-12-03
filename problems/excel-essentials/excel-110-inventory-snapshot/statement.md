# Inventory Snapshot

> Topic: **Excel Essentials & Cell References** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. Before a bank meeting the owner wants four numbers that summarise the warehouse.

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

Fill the highlighted cells **A2:D2** of the `Answer` sheet with formulas. Row 1 already holds the labels.

## Requirements

- `total_units` = sum of `stock_qty`; `inventory_cost` = Σ (`stock_qty` × `unit_cost`) **row by row**, in one `SUMPRODUCT` formula (no helper column).
- `weighted_unit_cost` = `inventory_cost` ÷ `total_units`, rounded to 2 decimals: products with more units weigh more.
- `avg_unit_price` = **simple** average of `unit_price` (the price list, not weighted by stock), rounded to 2 decimals.

## Output

Answer table (range A1:D2), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_units` | Sum of `stock_qty` |
| 2 | `inventory_cost` | Σ `stock_qty` × `unit_cost` over all products (not rounded) |
| 3 | `avg_unit_price` | Simple average of `unit_price`, 2 decimals |
| 4 | `weighted_unit_cost` | `inventory_cost` ÷ `total_units`: average cost of one unit in stock, 2 decimals |

**Row order:** One row (row 2).

## Example output on the sample data (1/1 rows)

| total_units | inventory_cost | avg_unit_price | weighted_unit_cost |
|---|---|---|---|
| 326 | 30697.09 | 154.98 | 94.16 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `SUMPRODUCT` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
