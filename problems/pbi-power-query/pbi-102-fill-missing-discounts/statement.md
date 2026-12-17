# Fill the Missing Discounts

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

In `orders_raw`, some orders have an empty `discount_pct`: the checkout did not record a discount, so it is 0%.

## Requirements

- Start from `orders_raw`.
- Replace the empty (`null`) values of `discount_pct` with `0` (**Replace Values**, value to find: `null`).
- Keep `order_id`, `discount_pct`.

## Output

The table the last step returns, with the columns `order_id`, `discount_pct` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

