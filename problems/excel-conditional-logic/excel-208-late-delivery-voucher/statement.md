# Late Delivery Voucher

> Topic: **Conditional Logic** · Difficulty: **medium** · Tool: **Excel (formulas)**

## Context

You are the Data Analyst of **FreshCart**, a (fictional) grocery-delivery start-up. Operations export the day's orders to a workbook and ask you to turn their business rules into formulas. Late orders receive a voucher for the next basket.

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

- Only orders with status **"Late"** receive a voucher; every other order gets 0.
- A late **Gold** order gets **10**, a late order of any other tier gets **5** (an `IF` inside the `IF`).
- **Cancelled** orders were never delivered: they get 0 (test `= "Late"`, not `<> "Delivered"`).

## Output

Answer table (range A1:B13), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `order_id` | `order_id` of the same row of `orders` |
| 2 | `voucher` | 10 (late, Gold), 5 (late, other tier) or 0 |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (12/12 rows)

| order_id | voucher |
|---|---|
| 7987 | 0 |
| 7988 | 0 |
| 7989 | 0 |
| 7990 | 5 |
| 7991 | 0 |
| 7992 | 0 |
| 7993 | 10 |
| 7994 | 0 |
| 7995 | 0 |
| 7996 | 5 |
| 7997 | 0 |
| 7998 | 0 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `IF` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
