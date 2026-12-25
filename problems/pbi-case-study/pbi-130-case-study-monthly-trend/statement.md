# Capstone 2: Revenue Trend and YoY

> Course: **Power BI Fundamentals** · Topic: **Deployment, Governance & Capstone** · Difficulty: **medium** · Type: **DAX**

## Context

The middle tier explains when growth happened: a line chart of monthly revenue in 2025 against 2024, with the growth rate in the tooltip.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-130.webp)

## Requirements

- `Revenue`: `sales_amount` of Completed orders.
- `Revenue LY`: `Revenue` of the same month last year.
- `Revenue YoY %`: change relative to last year, as a fraction.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue LY`, `Revenue YoY %` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

