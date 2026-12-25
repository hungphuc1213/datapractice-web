# Build the Shipping Extract

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

The logistics partner receives a daily extract. The data-sharing agreement limits it to five fields, so every other column of `orders_raw` must stay inside UrbanCart.

![The raw table in the Power Query Editor.](/pbi/pq-editor.webp)

## Requirements

- Start the query from `orders_raw` (**Source**).
- Keep only `order_id`, `order_date`, `customer_id`, `quantity`, `status` (**Choose Columns**).

## Output

The table the last step returns, with the columns `order_id`, `order_date`, `customer_id`, `quantity`, `status` (row order does not matter). Source tables: `orders_raw` (see the *Data* tab).

