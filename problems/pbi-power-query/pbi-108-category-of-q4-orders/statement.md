# Enrich Q4 Orders with Category

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

`orders_2025_q4` (October to December 2025) carries only the `product_id` key. The category manager wants to read the peak season by product category, without losing a single order.

![The Merge dialog between the Q4 orders and products.](/pbi/pq-merge.webp)

## Requirements

- Start from `orders_2025_q4`.
- **Merge Queries** with `products` on `product_id` (**Left Outer**) and expand only `category` (no prefix).
- Keep `order_id`, `category`.

## Output

The table the last step returns, with the columns `order_id`, `category` (row order does not matter). Source tables: `orders_2025_q4`, `products` (see the *Data* tab).

