# Segment Discount (Two-step Lookup)

> Topic: **Lookup & Reference** · Difficulty: **hard** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; names, prices and rates live on other sheets, so most reports start with a lookup. Business and Education customers have a contract discount by segment. Guest orders use an ID that is not in `customers`.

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

**Sheet `segment_rates`** — 3 segments in rows 2-4

| Column | Name | Type | Description |
|---|---|---|---|
| A | `segment` | text | Customer segment |
| B | `discount_pct` | number | Contract discount of the segment |

## Answer sheet

Fill the highlighted cells **A2:B21** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…

## Requirements

- Two steps: customer_id -> `segment` (customers), then segment -> `discount_pct` (segment_rates). Nest the first XLOOKUP inside the second.
- An unknown customer gets **0**: wrap everything in `IFNA(…, 0)`.
- The first step returns `customers!D` (segment).

## Output

Answer table (range A1:B21), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `discount_pct` | Contract discount of the customer's segment; 0 for unknown customers |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (20/20 rows)

| order_id | discount_pct |
|---|---|
| 70143 | 0.07 |
| 70144 | 0.07 |
| 70145 | 0 |
| 70146 | 0.07 |
| 70147 | 0.15 |
| 70148 | 0.07 |
| 70149 | 0 |
| 70150 | 0.15 |
| 70151 | 0 |
| 70152 | 0.15 |
| 70153 | 0 |
| 70154 | 0 |
| 70155 | 0.07 |
| 70156 | 0.15 |
| 70157 | 0 |
| 70158 | 0.07 |
| 70159 | 0.07 |
| 70160 | 0.15 |
| 70161 | 0.15 |
| 70162 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `XLOOKUP`, `IFNA` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
