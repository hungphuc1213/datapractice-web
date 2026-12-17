-- Expected verdict: WA
-- Bug: filters returned sales in WHERE, so the return rate is always 0
-- Bug (vi): lọc giao dịch bị trả ở WHERE nên tỉ lệ trả luôn bằng 0
SELECT region, SUM(amount) AS net_revenue, COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) AS online_revenue,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) * 100.0 / SUM(amount), 1) AS online_share,
       ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1) AS return_rate
FROM sales WHERE NOT returned GROUP BY region ORDER BY region;
