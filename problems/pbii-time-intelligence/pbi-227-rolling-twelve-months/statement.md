# The Last Twelve Months

> Course: **Intermediate Power BI** · Topic: **Advanced Time Intelligence** · Difficulty: **hard** · Type: **DAX**

## Context

The bank that finances the stock looks at one number: revenue of the last twelve months. Because it always covers a full year, holidays and campaigns weigh the same in every month of the report.

## Requirements

- `Revenue`: `sales_amount` of **Completed** orders.
- `Revenue 12M`: `Revenue` of the twelve **whole** months that end with this month.
- `Revenue 12M Growth %`: change against the twelve months that ended one year earlier.
- Both are **blank** when the month itself has no revenue.

## The graded visual

| Element | Setting |
|---|---|
| Rows | `dim_date[month]` |
| Values (measures to define) | `Revenue 12M`, `Revenue 12M Growth %` |
| Slicers / filters | `dim_date[year]` = 2026 |

## Data model

One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):

- `fact_orders.customer_id` → `dim_customer.customer_id`
- `fact_orders.product_id` → `dim_product.product_id`
- `fact_orders.channel_id` → `dim_channel.channel_id`
- `fact_orders.order_date` → `dim_date.date`

