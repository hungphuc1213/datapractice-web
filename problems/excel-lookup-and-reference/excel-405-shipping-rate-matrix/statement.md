# Shipping Rate from a Matrix

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. The courier's price list is a matrix: zones down column A, weight bands across row 1.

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

**Sheet `rates`** — 4 zones in rows 2-5, weight bands as column headers in B1:D1

| Column | Name | Type | Description |
|---|---|---|---|
| A | `zone` | text | Shipping zone |
| B | `w_0_1kg` | number (2 decimals) | Rate for parcels up to 1 kg (USD) |
| C | `w_1_5kg` | number (2 decimals) | Rate for 1-5 kg |
| D | `w_5_20kg` | number (2 decimals) | Rate for 5-20 kg |

## Answer sheet

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- Row of the matrix = position of the order's **zone** in `rates!$A$2:$A$5`; column = position of its **weight band** in `rates!$B$1:$D$1`.
- The header range `B1:D1` covers exactly the columns of the matrix `B2:D5`, so column 1 of the MATCH is column 1 of INDEX.
- All ranges are **absolute**.

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `shipping_rate` | Rate of the order's zone (row) and weight band (column) |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | shipping_rate |
|---|---|
| 74409 | 3.6 |
| 74410 | 20.3 |
| 74411 | 9.81 |
| 74412 | 6.2 |
| 74413 | 9.81 |
| 74414 | 20.3 |
| 74415 | 4.46 |
| 74416 | 6.55 |
| 74417 | 6.2 |
| 74418 | 5.7 |
| 74419 | 11.79 |
| 74420 | 11.79 |
| 74421 | 2 |
| 74422 | 6.2 |
| 74423 | 3.6 |
| 74424 | 4.46 |
| 74425 | 6.2 |
| 74426 | 6.2 |
| 74427 | 9.81 |
| 74428 | 3.16 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `INDEX`, `MATCH` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
