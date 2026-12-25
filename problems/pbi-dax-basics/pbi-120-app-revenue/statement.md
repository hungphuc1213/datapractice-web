# Isolate App Channel Revenue

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

The mobile team's yearly target is based on recognised revenue from the App channel. The figure must stay fixed on App, whatever the visual shows.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-120.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Revenue`: the same amount for **Completed** orders only.
- `App Revenue`: `Revenue` restricted to the channel named `App`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[year]` |
| Values (measures to define) | `App Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

