-- Expected verdict: WA
-- Bug: swaps before and after in the change
-- Bug (vi): đảo trước và sau khi tính thay đổi
WITH s AS (SELECT device, period, sessions, orders FROM funnel UNION ALL SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period),
     r AS (SELECT device, MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b, MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a FROM s GROUP BY device)
SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(b - a, 2) AS change_pp FROM r ORDER BY (device = 'Total'), device;
