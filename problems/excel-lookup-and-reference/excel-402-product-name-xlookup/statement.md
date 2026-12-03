# Product Name with XLOOKUP

> Topic: **Lookup & Reference** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Some old orders contain products that are no longer in the catalogue.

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

## Answer sheet

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- Look up `product_code` in `products!A` and return `product_name` (`products!B`).
- A code that is not in the catalogue shows `"Discontinued"` (4th argument of XLOOKUP).
- Both ranges are **absolute** (`$A$2:$A$11`, `$B$2:$B$11`).

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `product_name` | Name of the product, or "Discontinued" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | product_name |
|---|---|
| 74627 | Wireless Mouse |
| 74628 | Wireless Mouse |
| 74629 | Ergonomic Chair |
| 74630 | HD Webcam |
| 74631 | Ergonomic Chair |
| 74632 | Bluetooth Speaker |
| 74633 | HD Webcam |
| 74634 | Laptop Stand |
| 74635 | Portable SSD |
| 74636 | Noise Cancelling Headphones |
| 74637 | Wireless Mouse |
| 74638 | Laptop Stand |
| 74639 | HD Webcam |
| 74640 | Monitor Arm |
| 74641 | Wireless Mouse |
| 74642 | Monitor Arm |
| 74643 | Laptop Stand |
| 74644 | Laptop Stand |
| 74645 | Ergonomic Chair |
| 74646 | Monitor Arm |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `XLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
