# Quantity Discount Tiers (Approximate Match)

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Bulk orders get a discount by tier: a tier applies **from** its `min_qty` up to the next tier.

## Data

**Sheet `orders`** — 20 orders in rows 2-21, sorted by date

| Column | Name | Type | Description |
|---|---|---|---|
| A | `order_id` | number (integer) | Order ID |
| B | `customer_id` | number (integer) | Customer ID (see `customers`) |
| C | `product_code` | text | Product code (see `products`) |
| D | `qty` | number (integer) | Units ordered |
| E | `zone` | text | Shipping zone (Zone 1-4) |
| F | `weight_band` | text | Parcel weight band: w_0_1kg, w_1_5kg or w_5_20kg |
| G | `order_date` | date | Order date (orders are sorted by date) |

**Sheet `qty_discounts`** — 4 tiers in rows 2-5

| Column | Name | Type | Description |
|---|---|---|---|
| A | `min_qty` | number (integer) | Smallest quantity of the tier (sorted ascending, first row 1) |
| B | `discount_pct` | number | Discount of the tier (0.05 = 5%) |

## Answer sheet

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- Use an **approximate** match (`VLOOKUP(…, TRUE)`): most quantities are between two thresholds.
- The tier is the **largest threshold <= qty** (a quantity exactly on a threshold gets that tier).
- The tier table `qty_discounts!$A$2:$B$5` is **absolute**.

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `discount_pct` | Rate of the tier the quantity falls in |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | discount_pct |
|---|---|
| 77196 | 0 |
| 77197 | 0.1 |
| 77198 | 0.1 |
| 77199 | 0 |
| 77200 | 0 |
| 77201 | 0 |
| 77202 | 0 |
| 77203 | 0 |
| 77204 | 0.05 |
| 77205 | 0 |
| 77206 | 0.12 |
| 77207 | 0.05 |
| 77208 | 0 |
| 77209 | 0 |
| 77210 | 0 |
| 77211 | 0 |
| 77212 | 0 |
| 77213 | 0 |
| 77214 | 0 |
| 77215 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `VLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
