-- Expected verdict: WA
-- Bug: counts cancelled and returned orders too
-- Bug (vi): tính cả đơn bị hủy và bị trả
WITH done AS (SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv FROM orders GROUP BY order_date)
SELECT t.day, t.sessions, COALESCE(d.orders, 0) AS orders, COALESCE(d.gmv, 0) AS gmv,
       ROUND(d.gmv::numeric / d.orders, 0) AS aov, ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
FROM daily_traffic t LEFT JOIN done d ON d.order_date = t.day ORDER BY t.day;
