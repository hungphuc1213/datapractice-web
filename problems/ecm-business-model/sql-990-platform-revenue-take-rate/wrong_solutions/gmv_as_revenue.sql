-- Expected verdict: WA
-- Bug: books the full 3P price as revenue
-- Bug (vi): ghi toàn bộ giá trị 3P là doanh thu
SELECT category, SUM(amount) AS gmv, ROUND(SUM(amount), 0) AS platform_revenue,
       ROUND(SUM(amount) FILTER (WHERE model = '3P') * 100.0 / NULLIF(SUM(amount) FILTER (WHERE model = '3P'), 0), 2) AS take_rate_pct
FROM orders WHERE status = 'delivered' GROUP BY category ORDER BY category;
