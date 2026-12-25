# Sell-through and Weeks of Cover

> Course: **E-commerce & Retail Analytics** · Topic: **Assortment & Stock** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace. The category manager plans the next purchase from the last 4 full weeks (2 to 29 March 2026). Some products sell out, others sleep in the warehouse.

## Data

**`inventory`**

| Column | Type | Description |
|---|---|---|
| `sku` | TEXT | product code |
| `category` | TEXT | category |
| `opening_stock` | INTEGER | units on 2 March, before sales |
| `received` | INTEGER | units received during the 4 weeks |

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sale_date` | DATE | day |
| `sku` | TEXT | product code |
| `units` | INTEGER | units sold |

## Requirements

- One row per `sku` of `inventory`, including products without any sale (`units_sold` = 0).
- `sell_through_pct` = units sold / (`opening_stock` + `received`) × 100, 2 decimals.
- `weeks_of_cover` = closing stock / average weekly sales, 1 decimal. The average always covers **4 weeks**. NULL when nothing was sold.
- `stock_status`: `no sales`, else `reorder` (cover below 2 weeks), `overstock` (above 12 weeks) or `ok`. Compare the unrounded cover.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | product |
| 2 | `units_sold` | units sold |
| 3 | `sell_through_pct` | % of available stock sold |
| 4 | `weeks_of_cover` | weeks the stock will last |
| 5 | `stock_status` | action label |

**Sorting:** By `sku` A→Z.

## Example output on the sample data (12/12 rows)

| sku | units_sold | sell_through_pct | weeks_of_cover | stock_status |
|---|---|---|---|---|
| SKU-01 | 94 | 34.81 | 7.5 | ok |
| SKU-02 | 0 | 0 | NULL | no sales |
| SKU-03 | 135 | 63.68 | 2.3 | ok |
| SKU-04 | 39 | 37.14 | 6.8 | ok |
| SKU-05 | 0 | 0 | NULL | no sales |
| SKU-06 | 0 | 0 | NULL | no sales |
| SKU-07 | 65 | 34.76 | 7.5 | ok |
| SKU-08 | 46 | 83.64 | 0.8 | reorder |
| SKU-09 | 214 | 84.92 | 0.7 | reorder |
| SKU-10 | 69 | 34.85 | 7.5 | ok |
| SKU-11 | 0 | 0 | NULL | no sales |
| SKU-12 | 18 | 33.96 | 7.8 | ok |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
