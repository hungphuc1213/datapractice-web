# Extract Cancelled Orders for Win-back

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

Customer Success launches a win-back campaign for customers with a cancelled order. The list must be complete: `orders_raw` has duplicated rows, and `status` is typed in many ways (`cancelled`, ` Cancelled`, `CANCELLED`...).

![The status column before cleaning: one status, many spellings.](/pbi/pq-status.webp)

## Requirements

- Remove the duplicate rows (every column).
- Clean `status` with **Trim** then **Capitalize Each Word**.
- Keep the rows whose `status` equals `Cancelled`.
- Keep `order_id`, `customer_id`, `status`.

## Output

The table the last step returns, with the columns `order_id`, `customer_id`, `status` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

