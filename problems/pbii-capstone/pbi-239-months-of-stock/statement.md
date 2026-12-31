# Part 3: How Long Will the Stock Last?

> Course: **Intermediate Power BI** · Topic: **Capstone: Report to the Board** · Difficulty: **medium** · Type: **DAX**

## Context

Purchasing wants money for new goods. Before saying yes, the board asks how long the goods already in the warehouses will last at the current pace of sales. Christmas sells more than spring, so the pace must come from a full year.

## Requirements

- `Closing Stock`: `stock_units` on the last day that has a count. `fact_stock` has no relationship with `dim_product`, so pass the category on yourself.
- `Avg Monthly Units`: `quantity` of **Completed** orders in the 12 months up to the last order date (July 2025 to June 2026), divided by 12.
- `Months of Cover`: `Closing Stock` / `Avg Monthly Units`.
- `Purchasing`: `Stop buying` above 24 months, `Buy less` above 12, otherwise `Keep buying`.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_product[category]` (with the Total row) |
| Values (measures to define) | `Closing Stock`, `Avg Monthly Units`, `Months of Cover`, `Purchasing` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`
- `fact_stock.count_date` → `dim_date.date`

