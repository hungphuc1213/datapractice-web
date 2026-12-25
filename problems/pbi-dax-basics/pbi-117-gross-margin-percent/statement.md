# Analyse Gross Margin by Category

> Course: **Power BI Fundamentals** · Topic: **DAX & Evaluation Context** · Difficulty: **medium** · Type: **DAX**

## Context

Finance compares the profitability of product categories. `cost_amount` holds the purchase cost of each order.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-117.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- `Total Cost`: sum of `cost_amount`.
- `Margin %`: gross margin as a share of **revenue**, as a fraction (0.28 means 28%).

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` |
| Values (measures to define) | `Margin %` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

