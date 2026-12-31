# Growth against Last Month

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **medium** · Type: **DAX**

## Context

The weekly meeting looks at growth against the previous month. The current chart has two problems: the line is flat at 0%, and July, which has no orders yet, shows −100%.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue PM`: `Revenue` of the previous month.
- `MoM %`: change against the previous month, as a fraction. **Blank** when the month itself has no revenue.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue`, `Revenue PM`, `MoM %` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

