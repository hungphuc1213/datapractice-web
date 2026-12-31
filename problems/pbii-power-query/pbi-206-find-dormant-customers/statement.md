# Customers Without an Order This Year

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

Half of 2026 has gone by. Marketing wants to call back the consumers who have not placed a single order this year. A cancelled order still counts as contact, so the status does not matter here.

## Requirements

- Start from `dim_customer` and keep the `Consumer` segment.
- Keep only the customers **without** a row in `orders_2026_raw` (**Merge Queries**, Left Anti, on `customer_id`).
- Keep `customer_id`, `full_name`, `city`.

## Output

The table the last step returns, with the columns `customer_id`, `full_name`, `city`, in this order (row order does not matter). Source tables: `dim_customer`, `orders_2026_raw` (see the *Data* tab).

