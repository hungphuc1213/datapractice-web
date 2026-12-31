# Repair: Shares That Do Not Reach 100%

> Course: **Intermediate Power BI** · Topic: **Interactive Reports** · Difficulty: **medium** · Type: **DAX**

## Context

A reader picks three categories in the slicer and expects shares that add up to 100%. The report still divides by all five categories, so the visible rows add up to less. The formula in the editor is the current one. Repair it.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Share of Selection %`: `Revenue` of the category divided by the `Revenue` of the categories **chosen in the slicer**. The Total row shows 1.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` (with the Total row) |
| Values (measures to define) | `Revenue`, `Share of Selection %` |
| Slicers / filters | `dim_date[year]` = 2025, `dim_product[category]` = Beauty, Electronics, Fashion |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

