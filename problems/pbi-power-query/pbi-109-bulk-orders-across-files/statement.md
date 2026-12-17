# Bulk Orders Across Both Files

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The warehouse prepares special packaging for orders of 5 items or more and wants the 2024-2025 list, split between `orders_raw` (to September 2025) and `orders_2025_q4`.

## Requirements

- Start from `orders_raw` and **Append** `orders_2025_q4`.
- Remove the duplicate rows.
- Keep the orders with `quantity` ≥ 5.
- Keep `order_id`, `quantity`.

## Output

The table the last step returns, with the columns `order_id`, `quantity` (row order does not matter). Source tables: `orders_raw`, `orders_2025_q4` (see the *Data* tab).

