-- Expected verdict: WA
-- Bug: AOV divides GMV by sessions
-- Bug (vi): AOV chia GMV cho số phiên
WITH done AS (SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv FROM orders WHERE status = 'completed' GROUP BY order_date)
SELECT t.day, t.sessions, COALESCE(d.orders, 0) AS orders, COALESCE(d.gmv, 0) AS gmv,
       ROUND(d.gmv::numeric / t.sessions, 0) AS aov, ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
FROM daily_traffic t LEFT JOIN done d ON d.order_date = t.day ORDER BY t.day;
