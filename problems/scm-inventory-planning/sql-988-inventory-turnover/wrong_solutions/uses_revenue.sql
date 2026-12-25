-- Expected verdict: WA
-- Bug: divides revenue by stock at cost: two different price levels
-- Bug (vi): lấy doanh thu chia tồn theo giá vốn: hai mặt bằng giá khác nhau
WITH c AS (SELECT category, SUM(units::bigint * unit_price) AS cogs FROM sales WHERE sale_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31' GROUP BY category),
i AS (SELECT category, AVG(stock_value) AS avg_stock FROM stock_snapshots  GROUP BY category)
SELECT i.category, COALESCE(c.cogs, 0) AS cogs, ROUND(i.avg_stock, 0) AS avg_stock_value, ROUND(COALESCE(c.cogs, 0) / i.avg_stock, 2) AS turnover,
       ROUND(90 * i.avg_stock / c.cogs, 1) AS days_on_hand
FROM i LEFT JOIN c ON c.category = i.category ORDER BY turnover, i.category;
