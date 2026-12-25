# Deduplicate the Order Export

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

Row counts do not reconcile: the export job ran twice on some days, so `orders_raw` contains rows that are identical on every column. Left untreated, they inflate revenue.

![Orders exported twice: the same row appears again.](/pbi/pq-duplicates.webp)

## Requirements

- Start from `orders_raw`.
- **Remove Duplicates** on **every column** (rows identical on all columns).
- Keep `order_id`, `status`.

## Output

The table the last step returns, with the columns `order_id`, `status` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

