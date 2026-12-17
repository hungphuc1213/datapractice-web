-- Expected verdict: WA
-- Bug: groups the events only: days without purchases disappear
-- Bug (vi): chỉ GROUP BY events: ngày không có đơn mua biến mất
SELECT event_time::date AS day, COUNT(*) AS purchases, COUNT(DISTINCT user_id) AS buyers FROM events
WHERE event = 'purchase' AND event_time >= '2026-03-01' AND event_time < '2026-03-15' GROUP BY 1 ORDER BY 1;
