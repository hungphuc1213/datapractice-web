# Latest Order per Customer

> Topic: **Lookup & Reference** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Account managers want each customer's most recent order. Orders are sorted by date.

## Data

**Sheet `customers`** — 12 customers in rows 2-13

| Column | Name | Type | Description |
|---|---|---|---|
| A | `customer_id` | number (integer) | Customer ID (the list is **not** sorted) |
| B | `customer_name` | text | Full name |
| C | `city` | text | City |
| D | `segment` | text | Consumer, Business or Education |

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

## Answer sheet

Fill the highlighted cells **A2:B13** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per customer, in the order of the `customers` sheet; `customer_id` is a reference to `customers!A2`, `customers!A3`…

## Requirements

- The orders are sorted by date, so the latest order is the **last** match: XLOOKUP with `search_mode` **-1** (from the bottom).
- A customer with no order shows **0** (if_not_found).
- Both ranges are **absolute**.

## Output

Answer table (range A1:B13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `customer_id` | `customer_id` of the same row of `customers` |
| 2 | `last_order_id` | order_id of the customer's most recent order, or 0 |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| customer_id | last_order_id |
|---|---|
| 231 | 74060 |
| 128 | 74075 |
| 245 | 0 |
| 294 | 74072 |
| 263 | 74068 |
| 256 | 74071 |
| 173 | 74064 |
| 389 | 74073 |
| 321 | 74074 |
| 390 | 0 |
| 181 | 74059 |
| 228 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `XLOOKUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
