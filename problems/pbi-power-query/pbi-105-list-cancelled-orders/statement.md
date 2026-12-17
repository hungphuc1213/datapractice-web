# List the Cancelled Orders

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

Customer service calls back every customer whose order was cancelled. `orders_raw` repeats some orders, and `status` is typed in many ways (`cancelled`, ` Cancelled`, `CANCELLED`...).

## Requirements

- Remove the duplicate rows (every column).
- Clean `status` with **Trim** then **Capitalize Each Word**.
- Keep the rows whose `status` equals `Cancelled`.
- Keep `order_id`, `customer_id`, `status`.

## Output

The table the last step returns, with the columns `order_id`, `customer_id`, `status` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

