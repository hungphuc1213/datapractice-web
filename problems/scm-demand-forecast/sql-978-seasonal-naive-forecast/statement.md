# Same Month Last Year

> Course: **Supply Chain & Logistics Analytics** · Topic: **Demand Forecasting** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. Fans sell in summer, heaters in winter. The simplest honest forecast for such products is the same month last year. Measure how good it would have been in 2026.

## Data

**`monthly_sales`**

| Column | Type | Description |
|---|---|---|
| `sku` | TEXT | product |
| `month` | DATE | first day of the month; some months of 2025 are missing |
| `units` | INTEGER | units sold |

## Requirements

- Forecast of a 2026 month = `units` of the **same month in 2025**.
- Keep only the 2026 months that have that value. Do not replace a missing month by 0.
- `wape_pct` = sum of |forecast − actual| / sum of actual × 100 over these months, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `sku` | product |
| 2 | `months_compared` | months with a forecast |
| 3 | `actual_units` | actual |
| 4 | `forecast_units` | forecast |
| 5 | `wape_pct` | WAPE |

**Sorting:** By `sku` A→Z.

## Example output on the sample data (3/3 rows)

| sku | months_compared | actual_units | forecast_units | wape_pct |
|---|---|---|---|---|
| Fan | 6 | 1657 | 1475 | 11.47 |
| Heater | 5 | 863 | 771 | 13.21 |
| Rice | 5 | 1621 | 1380 | 14.87 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
