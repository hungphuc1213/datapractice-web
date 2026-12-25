# Inventory Turnover and Days on Hand

> Course: **Supply Chain & Logistics Analytics** · Topic: **Inventory Planning** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Vela Express stores goods for a grocery chain. The client asks how fast its money moves through the warehouse in Q1 2026 (90 days).

## Data

**`stock_snapshots`**

| Column | Type | Description |
|---|---|---|
| `snapshot_date` | DATE | month end, from 31 Dec 2025 to 31 Mar 2026 |
| `category` | TEXT | category |
| `stock_value` | BIGINT | stock value **at cost** (VND) |

**`sales`**

| Column | Type | Description |
|---|---|---|
| `sale_date` | DATE | day; the table also holds days outside Q1 |
| `category` | TEXT | category |
| `units` | INTEGER | units sold |
| `unit_price` | INTEGER | selling price (VND) |
| `unit_cost` | INTEGER | cost price (VND) |

## Requirements

- `cogs` = `units` × `unit_cost` of the sales from 1 January to 31 March 2026.
- `avg_stock_value` = mean of the **four** month-end snapshots (0 decimals in the output).
- `turnover` = `cogs` / average stock, 2 decimals; `days_on_hand` = 90 × average stock / `cogs`, 1 decimal. Use the unrounded average.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `category` | category |
| 2 | `cogs` | cost of goods sold |
| 3 | `avg_stock_value` | average stock |
| 4 | `turnover` | times stock is renewed |
| 5 | `days_on_hand` | days of stock |

**Sorting:** By `turnover` ascending, then `category` A→Z.

## Example output on the sample data (3/3 rows)

| category | cogs | avg_stock_value | turnover | days_on_hand |
|---|---|---|---|---|
| Snacks | 24391000 | 14900000 | 1.64 | 55 |
| Household | 74679000 | 29800000 | 2.51 | 35.9 |
| Beverage | 73479000 | 26950000 | 2.73 | 33 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
