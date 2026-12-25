# Derive Unit Margin and Price Band

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

Merchandising is planning promotions by price segment. It needs the unit margin of each product and a price band to group them.

![The products table and the Add column tab.](/pbi/pq-add-column.webp)

## Requirements

- Start from `products`.
- **Custom Column** `margin` = `[list_price] - [unit_cost]`.
- **Conditional Column** `price_band`: `Budget` if `list_price` < 500000, else `Mid-range` if `list_price` < 2000000, else `Premium`.
- Keep `product_id`, `margin`, `price_band`.

## Output

The table the last step returns, with the columns `product_id`, `margin`, `price_band` (row order does not matter). Source tables: `products` (see the *Data* tab).

