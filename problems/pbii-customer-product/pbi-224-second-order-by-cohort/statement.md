# Do New Customers Come Back?

> Course: **Intermediate Power BI** · Topic: **Customer and Product Analysis** · Difficulty: **hard** · Type: **DAX**

## Context

A cohort is a group of customers who started in the same quarter. Comparing cohorts shows whether the customers won lately are as good as the early ones: how many order a second time within 90 days?

## Requirements

- Create `dim_customer[cohort]`: year and quarter of the first **Completed** order, written like `2024-Q1`. Customers without one get `No order`.
- `Cohort Size`: number of customers.
- `Back in 90 Days %`: share of the cohort with another Completed order on a **later** day, at most 90 days after the first.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[cohort]` |
| Values (measures to define) | `Cohort Size`, `Back in 90 Days %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

