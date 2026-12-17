# Remove Duplicate Orders

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

The export job ran twice on some days, so `orders_raw` repeats a few orders: identical rows on every column.

## Requirements

- Start from `orders_raw`.
- **Remove Duplicates** on **every column** (rows identical on all columns).
- Keep `order_id`, `status`.

## Output

The table the last step returns, with the columns `order_id`, `status` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

