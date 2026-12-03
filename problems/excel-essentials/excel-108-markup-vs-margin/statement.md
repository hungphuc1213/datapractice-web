# Markup vs Margin

> Topic: **Excel Essentials & Cell References** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one physical store. The owner keeps everything in one workbook and asks you for a few formulas. Suppliers talk about **markup** (profit on cost), the owner about **margin** (profit on the selling price). You show both side by side.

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

Fill the highlighted cells **A2:C11** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).

## Requirements

- `markup_pct` divides the profit by the **cost**, `margin_pct` divides it by the **price**.
- The profit is (`unit_price` − `unit_cost`): put it in **parentheses** before dividing.
- Both as **decimals** rounded to **4 places** (0.4250 is shown as 42.50%): do not multiply by 100.

## Output

Answer table (range A1:C11), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | `product_id` of the same row of `products` |
| 2 | `markup_pct` | (`unit_price` − `unit_cost`) ÷ `unit_cost`, 4 decimals |
| 3 | `margin_pct` | (`unit_price` − `unit_cost`) ÷ `unit_price`, 4 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (10/10 rows)

| product_id | markup_pct | margin_pct |
|---|---|---|
| 780 | 0.9979 | 0.4995 |
| 781 | 0.4074 | 0.2895 |
| 784 | 0.861 | 0.4627 |
| 785 | 0.908 | 0.4759 |
| 786 | 0.3559 | 0.2625 |
| 790 | 0.3276 | 0.2467 |
| 791 | 1.0213 | 0.5053 |
| 792 | 0.924 | 0.4802 |
| 793 | 0.628 | 0.3857 |
| 794 | 1.1324 | 0.531 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `ROUND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
