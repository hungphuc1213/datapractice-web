# Customer Name with VLOOKUP

> Topic: **Lookup & Reference** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. The packing slips must show the customer's name.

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

**Sheet `customers`** — 12 customers in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `customer_id` | number (integer) | Customer ID (the list is **not** sorted) |
| B | `customer_name` | text | Full name |
| C | `city` | text | City |
| D | `segment` | text | Consumer, Business or Education |

## Answer sheet

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- Exact match: the 4th argument of VLOOKUP is **FALSE** (the customer list is not sorted).
- The table is **absolute**: `customers!$A$2:$D$13`, the same for every order.
- Return the **2nd** column of the table (`customer_name`).

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `customer_name` | Name of the order's customer |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | customer_name |
|---|---|
| 75490 | Thao Nguyen |
| 75491 | Nam Tran |
| 75492 | Binh Pham |
| 75493 | Nam Vo |
| 75494 | Vy Hoang |
| 75495 | Vy Hoang |
| 75496 | Khanh Hoang |
| 75497 | Nam Tran |
| 75498 | Vy Dang |
| 75499 | Thao Nguyen |
| 75500 | Nam Pham |
| 75501 | Vy Hoang |
| 75502 | Vy Hoang |
| 75503 | Quan Vo |
| 75504 | Vy Hoang |
| 75505 | Vy Hoang |
| 75506 | Khanh Hoang |
| 75507 | Minh Tran |
| 75508 | Vy Hoang |
| 75509 | Binh Pham |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `VLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
