WITH f AS (SELECT a.sku, a.month, a.units AS actual, b.units AS forecast FROM monthly_sales a  JOIN monthly_sales b
             ON b.sku = a.sku AND b.month = (a.month - INTERVAL '1 year')::date WHERE a.month >= DATE '2026-01-01')
SELECT sku, COUNT(*) AS months_compared, SUM(actual) AS actual_units, SUM(COALESCE(forecast, 0)) AS forecast_units,
       ROUND(SUM(ABS(COALESCE(forecast, 0) - actual)) * 100.0 / SUM(actual), 2) AS wape_pct
FROM f GROUP BY sku ORDER BY sku;
