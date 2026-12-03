-- Expected verdict: WA
-- Bug: INNER JOIN drops the day without orders
-- Bug (vi): INNER JOIN làm mất ngày không có đơn
SELECT t.day, t.sessions, COUNT(*) AS orders, SUM(o.amount) AS gmv, ROUND(AVG(o.amount), 0) AS aov,
       ROUND(COUNT(*) * 100.0 / t.sessions, 2) AS conversion_rate
FROM daily_traffic t JOIN orders o ON o.order_date = t.day AND o.status = 'completed'
GROUP BY t.day, t.sessions ORDER BY t.day;
