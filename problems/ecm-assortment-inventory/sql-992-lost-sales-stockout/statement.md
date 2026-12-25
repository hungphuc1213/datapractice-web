# The Price of an Empty Shelf

> Course: **E-commerce & Retail Analytics** · Topic: **Assortment & Stock** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. When a product is out of stock the sales table shows 0, which looks like no demand. The buyer wants an estimate of the revenue lost from 1 to 14 June 2026.

## Data

**`products`**

| Column | Type | Description |
|---|---|---|
| `sku` | TEXT | product |
| `price` | INTEGER | price (VND) |

**`daily_stock`**

| Column | Type | Description |
|---|---|---|
| `sku` | TEXT | product |
| `day` | DATE | day |
| `units_sold` | INTEGER | units sold; can be 0 even with stock |
| `in_stock` | INTEGER | 1 = available all day, 0 = out of stock |

## Requirements

- `avg_daily_demand` = average `units_sold` on the days **in stock**, days with 0 sales included, 2 decimals.
- `lost_units` = average demand (not rounded) × days out of stock, 1 decimal; `lost_revenue` = the same × `price`, 0 decimals.
- Only products with at least one day out. When a product was **never** in stock the demand is unknown: return NULL, not 0.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | product |
| 2 | `days_out` | days out of stock |
| 3 | `avg_daily_demand` | demand per day in stock |
| 4 | `lost_units` | units not sold |
| 5 | `lost_revenue` | revenue lost (VND) |

**Sorting:** By `lost_revenue` descending, NULL last, then `sku` A→Z.

## Example output on the sample data (4/4 rows)

| sku | days_out | avg_daily_demand | lost_units | lost_revenue |
|---|---|---|---|---|
| SKU-05 | 6 | 8.63 | 51.8 | 26392500 |
| SKU-04 | 2 | 4.58 | 9.2 | 2658333 |
| SKU-03 | 1 | 4.38 | 4.4 | 2630769 |
| SKU-01 | 14 | NULL | NULL | NULL |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
