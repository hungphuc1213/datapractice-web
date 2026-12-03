# Orders to Review

> Topic: **Conditional Logic** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **FreshCart**, a (fictional) grocery-delivery start-up. Operations export the day's orders to a workbook and ask you to turn their business rules into formulas. Customer care calls back every cancelled order and every order with a low rating (1 or 2 stars).

## Data

**Sheet `orders`** — 12 orders in rows 2-13 on every test

| Column | Name | Type | Description |
|---|---|---|---|
| A | `order_id` | number (integer) | Order ID |
| B | `customer_tier` | text | Loyalty tier: Gold, Silver or Basic |
| C | `order_value` | number (2 decimals) | Basket value (USD) |
| D | `items` | number (integer) | Number of items (0 = gift card only) |
| E | `delivery_km` | number (2 decimals) | Distance from the warehouse (km) |
| F | `rating` | number (integer) | Customer rating 1-5 (blank = not rated) |
| G | `status` | text | Delivered, Late or Cancelled |
| H | `promised_min` | number (integer) | Delivery time promised (minutes) |
| I | `actual_min` | number (integer) | Actual delivery time (minutes) |

**Sheet `settings`** — one row (row 2): current business rules

| Column | Name | Type | Description |
|---|---|---|---|
| A | `free_ship_min` | number (2 decimals) | Basket value from which delivery is free (USD) |
| B | `big_order_min` | number (2 decimals) | Basket value of a big order (USD) |

## Answer sheet

Fill the highlighted cells **A2:B13** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`… (do not type the IDs).

## Requirements

- `Review` when the order is Cancelled **or** has a low rating: one reason is enough (`OR`).
- A low rating is **1 or 2** stars (`<= 2`).
- A **blank** rating is "not rated", not a low rating: `AND(orders!F2<>"",orders!F2<=2)`.

## Output

Answer table (range A1:B13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `review` | "Review" or "OK" |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| order_id | review |
|---|---|
| 6452 | OK |
| 6453 | Review |
| 6454 | OK |
| 6455 | Review |
| 6456 | OK |
| 6457 | OK |
| 6458 | OK |
| 6459 | OK |
| 6460 | OK |
| 6461 | OK |
| 6462 | OK |
| 6463 | Review |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `OR`, `AND` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
