# Shelf Price with VAT

> Topic: **Excel Essentials & Cell References** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. Shelf labels must show the price **including VAT**. The VAT rate lives in one cell of the `settings` sheet so the owner can change it once for the whole shop.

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

Fill the highlighted cells **A2:B11** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).

## Requirements

- `price_with_vat` = `unit_price` × (1 + `vat_rate`): the price **including** the tax, not the tax amount.
- Read the rate from `settings!A2` with an **absolute** reference (`settings!$A$2`) so it does not move when you fill down. Do not type the rate.
- Round the **final** price to **2 decimals** with `ROUND(..., 2)` (round the result, not the price before the tax).

## Output

Answer table (range A1:B11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | `product_id` of the same row of `products` |
| 2 | `price_with_vat` | `unit_price` × (1 + `vat_rate`), rounded to 2 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| product_id | price_with_vat |
|---|---|
| 330 | 155.16 |
| 331 | 53.12 |
| 334 | 201.25 |
| 336 | 163.92 |
| 338 | 291.26 |
| 339 | 169.34 |
| 340 | 51.54 |
| 344 | 108.11 |
| 345 | 59.71 |
| 348 | 223.74 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
