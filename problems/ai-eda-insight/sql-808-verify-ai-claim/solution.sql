WITH s AS (
    SELECT device, period, SUM(sessions) AS sessions, SUM(orders) AS orders FROM funnel GROUP BY device, period
    UNION ALL
    SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period
),
r AS (
    SELECT device,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
    FROM s
    GROUP BY device
)
SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
FROM r
ORDER BY (device = 'Total'), device;
