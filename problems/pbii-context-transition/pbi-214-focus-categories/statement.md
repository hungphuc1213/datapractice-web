# Focus Categories Only

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **medium** · Type: **DAX**

## Context

Electronics and Fashion are this year's focus. The report needs a column that shows their revenue and stays empty for the other categories. The first attempt showed the same number on all five rows.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Focus Revenue`: `Revenue` of Electronics and Fashion, **keeping** the category of the row. The Total row shows both together.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` (with the Total row) |
| Values (measures to define) | `Revenue`, `Focus Revenue` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

