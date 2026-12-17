-- Expected verdict: WA
-- Bug: return_rate is computed on amounts instead of counts
-- Bug (vi): return_rate tính theo tiền thay vì theo số giao dịch
SELECT region, SUM(amount) FILTER (WHERE NOT returned) AS net_revenue,
       COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) AS online_revenue,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) * 100.0 / SUM(amount) FILTER (WHERE NOT returned), 1) AS online_share,
       ROUND(SUM(amount) FILTER (WHERE returned) * 100.0 / SUM(amount), 1) AS return_rate
FROM sales GROUP BY region ORDER BY region;
