-- Expected verdict: WA
-- Bug: treats the 4-week total as if it were one week
-- Bug (vi): coi tổng 4 tuần như lượng bán của một tuần
WITH s AS (SELECT sku, SUM(units) AS sold FROM sales GROUP BY sku),
b AS (SELECT i.sku, COALESCE(s.sold, 0) AS sold, i.opening_stock + i.received AS available FROM inventory i LEFT JOIN s ON s.sku = i.sku)
SELECT sku, sold AS units_sold, ROUND(sold * 100.0 / available, 2) AS sell_through_pct,
       ROUND((available - sold) * 1.0 / NULLIF(sold, 0), 1) AS weeks_of_cover,
       CASE WHEN sold = 0 THEN 'no sales' WHEN (available - sold) * 1.0 / sold < 2 THEN 'reorder'
            WHEN (available - sold) * 1.0 / sold > 12 THEN 'overstock' ELSE 'ok' END AS stock_status
FROM b ORDER BY sku;
