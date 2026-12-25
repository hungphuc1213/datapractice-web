-- Expected verdict: WA
-- Bug: includes sales outside Q1
-- Bug (vi): tính cả lượt bán ngoài quý 1
WITH c AS (SELECT category, SUM(units::bigint * unit_cost) AS cogs FROM sales  GROUP BY category),
i AS (SELECT category, AVG(stock_value) AS avg_stock FROM stock_snapshots  GROUP BY category)
SELECT i.category, COALESCE(c.cogs, 0) AS cogs, ROUND(i.avg_stock, 0) AS avg_stock_value, ROUND(COALESCE(c.cogs, 0) / i.avg_stock, 2) AS turnover,
       ROUND(90 * i.avg_stock / c.cogs, 1) AS days_on_hand
FROM i LEFT JOIN c ON c.category = i.category ORDER BY turnover, i.category;
