WITH combined AS (
    SELECT week, device, sessions, orders FROM weekly_traffic
    UNION ALL
    SELECT week, 'ALL', SUM(sessions), SUM(orders) FROM weekly_traffic GROUP BY week
)
SELECT week, device, sessions, orders,
       ROUND(orders * 100.0 / sessions, 2) AS conversion_rate,
       ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
FROM combined
ORDER BY week, device;
