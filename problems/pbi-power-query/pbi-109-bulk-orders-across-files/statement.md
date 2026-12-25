# Consolidate Bulk Orders Across Extracts

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

Fulfilment reserves special packaging for orders of 5 items or more. The 2024-2025 history is split across two extracts: `orders_raw` (to September 2025) and `orders_2025_q4`.

![Both order files after an Append.](/pbi/pq-append.webp)

## Requirements

- Start from `orders_raw` and **Append** `orders_2025_q4`.
- Remove the duplicate rows.
- Keep the orders with `quantity` ≥ 5.
- Keep `order_id`, `quantity`.

## Output

The table the last step returns, with the columns `order_id`, `quantity` (row order does not matter). Source tables: `orders_raw`, `orders_2025_q4` (see the *Data* tab).

