# Shipping Fee Tiers

> Topic: **Conditional Logic** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **FreshCart**, a (fictional) grocery-delivery start-up. Operations export the day's orders to a workbook and ask you to turn their business rules into formulas. The fee rule: free from `free_ship_min`; otherwise 2.5 USD up to 5 km and 4.5 USD beyond.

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

- The free-shipping rule (`order_value` >= `settings!$A$2` -> 0) wins over the distance: test it **first**.
- Otherwise 2.5 when `delivery_km` is **at most 5** (`<= 5`, 5 km included).
- Every other order pays 4.5: end the `IFS` with `TRUE, 4.5` so no order is left without a fee.

## Output

Answer table (range A1:B13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `shipping_fee` | 0, 2.5 or 4.5 USD |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| order_id | shipping_fee |
|---|---|
| 5388 | 4.5 |
| 5389 | 0 |
| 5390 | 4.5 |
| 5391 | 0 |
| 5392 | 4.5 |
| 5393 | 4.5 |
| 5394 | 0 |
| 5395 | 4.5 |
| 5396 | 0 |
| 5397 | 0 |
| 5398 | 4.5 |
| 5399 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IFS` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
