-- Expected verdict: WA
-- Bug: divides the commission by the whole GMV, 1P included
-- Bug (vi): chia hoa hồng cho toàn bộ GMV, gồm cả 1P
SELECT category, SUM(amount) AS gmv, ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END), 0) AS platform_revenue,
       ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END) FILTER (WHERE model = '3P') * 100.0 / NULLIF(SUM(amount) FILTER (WHERE TRUE), 0), 2) AS take_rate_pct
FROM orders WHERE status = 'delivered' GROUP BY category ORDER BY category;
