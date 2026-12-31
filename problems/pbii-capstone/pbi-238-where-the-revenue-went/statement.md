# Part 2: Where Did the Revenue Go?

> Course: **Intermediate Power BI** · Topic: **Capstone: Report to the Board** · Difficulty: **hard** · Type: **DAX**

## Context

Revenue is down 10.9% on the first half of 2025. "Customers spend less" is the explanation everybody repeats. Check it: split the change into customers who stopped buying, customers who came in, and customers who bought in both periods.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders. Compare January–June 2026 with January–June 2025.
- `Change`: `Revenue` minus the revenue of the same period of 2025.
- `Lost`: revenue in the 2025 period of customers with no `Revenue` in the 2026 period, as a **negative** number.
- `Gained`: `Revenue` of customers who had none in the 2025 period.
- `Kept`: the change that comes from customers with revenue in both periods. `Lost` + `Gained` + `Kept` = `Change`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` (with the Total row) |
| Values (measures to define) | `Change`, `Lost`, `Gained`, `Kept` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

