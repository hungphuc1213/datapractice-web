# Validate Filter Propagation by Region

> Course: **Power BI Fundamentals** · Topic: **Dimensional Modeling** · Difficulty: **easy** · Type: **DAX**

## Context

Before the model goes live, the data team validates that a filter on a dimension reaches the fact. The test case is revenue by region: `region` lives in `dim_customer`, the amounts live in `fact_orders`.

![The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.](/pbi/visual-110.webp)

## Requirements

- `Total Revenue`: sum of `sales_amount`, every order status.
- No filter argument is needed: the relationship carries the region filter to the fact.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` |
| Values (measures to define) | `Total Revenue` |
| Slicers / filters | none |

## Data model

One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

