# Order Line Totals (Case Study)

> Topic: **Lookup & Reference** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Finance needs the amount of every order line: price from the catalogue, quantity discount by tier.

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

**Sheet `products`** — 10 products in rows 2-11 (discontinued products are no longer listed)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `product_code` | text | Product code |
| B | `product_name` | text | Product name |
| C | `category` | text | Category |
| D | `unit_price` | number (2 decimals) | Price of one unit (USD) |

**Sheet `qty_discounts`** — 4 tiers in rows 2-5

| Column | Name | Type | Description |
|---|---|---|---|
| A | `min_qty` | number (integer) | Smallest quantity of the tier (sorted ascending, first row 1) |
| B | `discount_pct` | number | Discount of the tier (0.05 = 5%) |

## Answer sheet

Fill the highlighted cells **A2:C21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- `unit_price` from `products` by `product_code`; a discontinued product (not found) has price **0** (`IFNA`).
- The discount rate comes from `qty_discounts` with an **approximate** match on `qty`.
- `line_total` = `qty` × `unit_price` × (1 − rate), rounded to 2 decimals.

## Output

Answer table (range A1:C21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `unit_price` | Price of the product; 0 if discontinued |
| 3 | `line_total` | qty × unit_price × (1 − tier discount), 2 decimals |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | unit_price | line_total |
|---|---|---|
| 77401 | 180.98 | 180.98 |
| 77402 | 151.98 | 607.92 |
| 77403 | 234.6 | 469.2 |
| 77404 | 26.97 | 107.88 |
| 77405 | 0 | 0 |
| 77406 | 0 | 0 |
| 77407 | 180.98 | 1375.45 |
| 77408 | 234.6 | 469.2 |
| 77409 | 243.38 | 1216.9 |
| 77410 | 111.85 | 335.55 |
| 77411 | 163.98 | 163.98 |
| 77412 | 111.85 | 223.7 |
| 77413 | 151.98 | 455.94 |
| 77414 | 111.85 | 223.7 |
| 77415 | 180.98 | 180.98 |
| 77416 | 163.98 | 327.96 |
| 77417 | 212.38 | 3249.41 |
| 77418 | 26.97 | 53.94 |
| 77419 | 243.38 | 973.52 |
| 77420 | 180.98 | 542.94 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `XLOOKUP`, `VLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
