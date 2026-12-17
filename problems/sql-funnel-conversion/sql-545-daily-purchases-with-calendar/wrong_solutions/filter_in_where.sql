-- Expected verdict: WA
-- Bug: puts `event = 'purchase'` in WHERE, which turns the LEFT JOIN into an inner join
-- Bug (vi): đặt `event = 'purchase'` ở WHERE, biến LEFT JOIN thành INNER JOIN
WITH cal AS (SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day)
SELECT c.day, COUNT(e.user_id) AS purchases, COUNT(DISTINCT e.user_id) AS buyers FROM cal c
LEFT JOIN events e ON e.event_time >= c.day AND e.event_time < c.day + 1 WHERE e.event = 'purchase'
GROUP BY c.day ORDER BY c.day;
