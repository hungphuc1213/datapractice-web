-- Expected verdict: WA
-- Bug: COUNT(*) gives 1 on empty days
-- Bug (vi): COUNT(*) ra 1 vào ngày trống
WITH cal AS (SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day)
SELECT c.day, COUNT(*) AS purchases, COUNT(DISTINCT e.user_id) AS buyers FROM cal c
LEFT JOIN events e ON e.event = 'purchase' AND e.event_time >= c.day AND e.event_time < c.day + 1
GROUP BY c.day ORDER BY c.day;
