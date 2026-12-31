# Part 1: Did We Reach the Target?

> Course: **Intermediate Power BI** · Topic: **Capstone: Report to the Board** · Difficulty: **medium** · Type: **DAX**

## Context

It is July 2026 and the board meets on Friday. The first table of the report must answer one question: how did the first half of the year go? The draft says the company reached 100.9% of the target. The finance director does not believe it, because the revenue of the region *Unknown* is in there, and nobody ever set a target for it.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Target to Date`: targets of the months that already have orders (January to June). `fact_target` has no relationship with the region.
- `Achievement %`: revenue / target, counting only the revenue of regions **that have a target**, in the Total row too. Blank for a region without a target.
- `Growth %`: growth against the same six months of 2025, all regions included.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` (with the Total row) |
| Values (measures to define) | `Revenue`, `Target to Date`, `Achievement %`, `Growth %` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

