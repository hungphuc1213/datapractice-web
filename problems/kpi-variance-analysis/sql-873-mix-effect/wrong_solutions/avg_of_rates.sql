-- Expected verdict: WA
-- Bug: 'ALL' rate = average of the device rates (hides the mix effect)
-- Bug (vi): tỷ lệ 'ALL' = trung bình tỷ lệ các thiết bị (che mất mix effect)
WITH d AS (SELECT week, device, sessions, orders, orders * 100.0 / sessions AS cr FROM weekly_traffic),
     combined AS (SELECT week, device, sessions, orders, cr FROM d UNION ALL SELECT week, 'ALL', SUM(sessions), SUM(orders), AVG(cr) FROM d GROUP BY week)
SELECT week, device, sessions, orders, ROUND(cr, 2) AS conversion_rate,
       ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
FROM combined ORDER BY week, device;
