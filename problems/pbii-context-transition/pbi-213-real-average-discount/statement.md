# What Discount Do We Really Give?

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **medium** · Type: **DAX**

## Context

A 20% discount on a phone charger and a 20% discount on a monitor do not cost the same. The plain average of `discount_pct` treats them alike, so Finance wants the discount weighted by the money involved.

## Requirements

- Every order counts here, whatever its status.
- `Simple Avg Discount %`: average of `discount_pct`, divided by 100.
- `Weighted Discount %`: discount money / money before discount. For one order, the money before discount is `quantity × unit_price` and the discount money is that amount × `discount_pct` / 100.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Simple Avg Discount %`, `Weighted Discount %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

