# A Bonus Whose Total Adds Up

> Course: **Intermediate Power BI** · Topic: **Iterators & Context Transition** · Difficulty: **medium** · Type: **DAX**

## Context

Each category manager earns 2% of the 2025 revenue **above** 100,000,000. The rows of the report were right, but the Total row showed far more than the sum of the five bonuses, and Payroll refused it.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Bonus`: for each category, 2% of the `Revenue` above 100,000,000, and 0 below it. The Total row must equal the sum of the rows.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` (with the Total row) |
| Values (measures to define) | `Revenue`, `Bonus` |
| Slicers / filters | `dim_date[year]` = 2025 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

