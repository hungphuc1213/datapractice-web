# Orders by Channel and Status

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

Operations wants a small table to paste into an email: one row per channel, one column per order status, and the number of orders in each cell. The `status` text of the export is still messy.

## Requirements

- Start from `orders_2026_raw`.
- Clean `status` with **Trim** then **Capitalize Each Word**.
- Count the orders per `channel` and `status` (**Group By**).
- Turn the values of `status` into columns (**Pivot Column**).
- Keep `channel`, `Completed`, `Cancelled`, `Returned`, in this order.

## Output

The table the last step returns, with the columns `channel`, `Completed`, `Cancelled`, `Returned`, in this order (row order does not matter). Source tables: `orders_2026_raw` (see the *Data* tab).

