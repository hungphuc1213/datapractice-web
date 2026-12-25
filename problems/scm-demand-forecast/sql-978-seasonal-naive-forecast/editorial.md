## Approach

1. Join the table with itself: same `sku`, month minus one year.
2. `LAG(units, 12)` would break here because some months are missing.
3. Put `ABS` inside the `SUM`.

## Reference query

```sql
WITH f AS (SELECT a.sku, a.month, a.units AS actual, b.units AS forecast FROM monthly_sales a  JOIN monthly_sales b
             ON b.sku = a.sku AND b.month = (a.month - INTERVAL '1 year')::date WHERE a.month >= DATE '2026-01-01')
SELECT sku, COUNT(*) AS months_compared, SUM(actual) AS actual_units, SUM(COALESCE(forecast, 0)) AS forecast_units,
       ROUND(SUM(ABS(COALESCE(forecast, 0) - actual)) * 100.0 / SUM(actual), 2) AS wape_pct
FROM f GROUP BY sku ORDER BY sku;
```

## Common mistakes

- treats a missing month as a forecast of 0
- uses the month before instead of the same month last year

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
