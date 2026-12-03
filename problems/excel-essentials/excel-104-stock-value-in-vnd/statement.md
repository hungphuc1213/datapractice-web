# Stock Value in VND

> Topic: **Excel Essentials & Cell References** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. The accountant reports inventory in VND. Stock is valued **at cost**, and VND amounts are rounded to the nearest thousand.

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

**Sheet `settings`** — one row (row 2): the shop's current parameters

| Column | Name | Type | Description |
|---|---|---|---|
| A | `vat_rate` | number | VAT rate (0.08 = 8%) |
| B | `fx_rate` | number (integer) | VND for 1 USD |
| C | `target_margin` | number | Target gross margin on the selling price (0.4 = 40%) |

## Answer sheet

Fill the highlighted cells **A2:C11** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).

## Requirements

- `stock_value_usd` = `stock_qty` × `unit_cost`: stock is valued **at cost**, not at the selling price (no rounding).
- `stock_value_vnd` = `stock_value_usd` × `fx_rate`, reading the rate from `settings!B2` with an **absolute** reference.
- Round `stock_value_vnd` to the **nearest thousand** VND with `ROUND(x, -3)`.

## Output

Answer table (range A1:C11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | `product_id` of the same row of `products` |
| 2 | `stock_value_usd` | `stock_qty` × `unit_cost` (not rounded) |
| 3 | `stock_value_vnd` | `stock_value_usd` × `fx_rate`, rounded to the nearest thousand VND |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| product_id | stock_value_usd | stock_value_vnd |
|---|---|---|
| 820 | 0 | 0 |
| 821 | 1990.08 | 48080000 |
| 822 | 11656.33 | 281617000 |
| 826 | 4447.74 | 107457000 |
| 828 | 8321.53 | 201048000 |
| 829 | 2144.64 | 51815000 |
| 832 | 3244.92 | 78397000 |
| 834 | 9160.28 | 221312000 |
| 836 | 6535.65 | 157901000 |
| 837 | 2237.9 | 54068000 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
