# Add the Category to Q4 Orders

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

`orders_2025_q4` (October to December 2025) only has a `product_id`. The category manager needs the category of each order.

## Requirements

- Start from `orders_2025_q4`.
- **Merge Queries** with `products` on `product_id` (**Left Outer**) and expand only `category` (no prefix).
- Keep `order_id`, `category`.

## Output

The table the last step returns, with the columns `order_id`, `category` (row order does not matter). Source tables: `orders_2025_q4`, `products` (see the *Data* tab).

