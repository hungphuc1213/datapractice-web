# Part 4: What Should We Do?

> Course: **Intermediate Power BI** · Topic: **Capstone: Report to the Board** · Difficulty: **hard** · Type: **DAX**

## Context

The last table is the one the board will remember. For each region it says how much is missing, how much of the lost revenue would have to return to close the gap, and what to do. Bringing back up to 10% of the lost revenue is realistic for UrbanCart. Beyond that, a region also needs new customers.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders. `Target to Date`: targets of the months that already have orders (January to June). `fact_target` has no relationship with the region.
- `Gap to Target`: `Target to Date` − `Revenue`, or 0 when the region is ahead. Blank without a target. The **Total** adds up the gaps of the regions: a surplus in one region does not close the gap of another.
- `Win-back Needed %`: `Gap to Target` / revenue in January–June 2025 of the customers with no `Revenue` in January–June 2026. Blank without a target and in the Total row.
- `Recommendation`: no target → `Assign a region`; gap 0 → `Stay on plan`; needed up to and including 10% → `Win back customers`; above → `Win back and find new customers`. Blank in the Total row.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_customer[region]` (with the Total row) |
| Values (measures to define) | `Gap to Target`, `Win-back Needed %`, `Recommendation` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_target.month_start` → `dim_date.date`

