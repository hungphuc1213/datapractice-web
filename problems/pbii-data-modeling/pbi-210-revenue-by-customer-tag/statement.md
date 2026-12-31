# One Customer, Several Tags

> Course: **Intermediate Power BI** · Topic: **Advanced Data Modeling** · Difficulty: **medium** · Type: **DAX**

## Context

Marketing puts tags on customers, and one customer can carry several. `bridge_customer_tag` lists the pairs. With the model as it is, a tag on the rows does not filter the orders.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Tagged Revenue`: `Revenue` of the customers who carry the tag on the row.
- `Tag Share %`: `Tagged Revenue` divided by the revenue of all customers.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_tag[tag_name]` |
| Values (measures to define) | `Tagged Revenue`, `Tag Share %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `bridge_customer_tag.customer_id` → `dim_customer.customer_id`
- `bridge_customer_tag.tag_id` → `dim_tag.tag_id`

