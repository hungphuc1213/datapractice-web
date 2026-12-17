-- Expected verdict: WA
-- Bug: online revenue includes returned online sales
-- Bug (vi): doanh thu online tính cả giao dịch online bị trả
SELECT region, SUM(amount) FILTER (WHERE NOT returned) AS net_revenue,
       COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) AS online_revenue,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) * 100.0 / SUM(amount) FILTER (WHERE NOT returned), 1) AS online_share,
       ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1) AS return_rate
FROM sales GROUP BY region ORDER BY region;
