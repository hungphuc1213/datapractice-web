# Target Price and Price Gap

> Topic: **Excel Essentials & Cell References** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. The owner wants every product to reach the **target margin** of `settings!C2` and asks which prices are too low.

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

- `target_price` = `unit_cost` ÷ (1 − `target_margin`), rounded to 2 decimals (a margin is profit on the **price**, not a markup on cost).
- Read the margin from `settings!C2` with an **absolute** reference (`settings!$C$2`).
- `price_gap` = `unit_price` − `target_price` (use the rounded `target_price` cell), 2 decimals: **negative** means priced below target.

## Output

Answer table (range A1:C11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | `product_id` of the same row of `products` |
| 2 | `target_price` | Price that gives exactly the target margin: `unit_cost` ÷ (1 − `target_margin`), 2 decimals |
| 3 | `price_gap` | `unit_price` − `target_price`, 2 decimals (negative = priced below target) |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| product_id | target_price | price_gap |
|---|---|---|
| 550 | 201.15 | 25.64 |
| 552 | 40.69 | -1.67 |
| 554 | 138.82 | -41.58 |
| 555 | 46.89 | 1.35 |
| 556 | 155.31 | 25.99 |
| 560 | 272.44 | -16.26 |
| 561 | 82.47 | 14.9 |
| 564 | 167.6 | 19.84 |
| 565 | 45.22 | -12.21 |
| 566 | 161.53 | -17.32 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
