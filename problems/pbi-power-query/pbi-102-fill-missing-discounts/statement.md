# Impute Missing Discounts

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

Data profiling flags empty `discount_pct` values in `orders_raw`. The promotion team confirms the business rule: no value recorded means no promotion, that is 0%.

![The orders whose discount_pct is empty.](/pbi/pq-missing.webp)

## Requirements

- Start from `orders_raw`.
- Replace the empty (`null`) values of `discount_pct` with `0` (**Replace Values**, value to find: `null`).
- Keep `order_id`, `discount_pct`.

## Output

The table the last step returns, with the columns `order_id`, `discount_pct` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

