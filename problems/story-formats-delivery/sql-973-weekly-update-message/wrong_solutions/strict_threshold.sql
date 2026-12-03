-- Expected verdict: WA
-- Bug: uses > 5 / < −5, so exactly ±5 % counts as flat
-- Bug (vi): dùng > 5 / < −5, nên đúng ±5 % bị tính là flat
WITH r AS (SELECT MAX(report_date) AS last_day FROM kpi_daily),
w AS (
    SELECT k.kpi,
           SUM(k.amount) FILTER (WHERE k.report_date > r.last_day - 7) AS this_week,
           SUM(k.amount) FILTER (WHERE k.report_date <= r.last_day - 7 AND k.report_date > r.last_day - 14) AS last_week
    FROM kpi_daily k
    CROSS JOIN r
    GROUP BY k.kpi
)
SELECT kpi, this_week, last_week,
       ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct,
       CASE WHEN (this_week - last_week) * 100.0 / last_week > 5 THEN 'up'
            WHEN (this_week - last_week) * 100.0 / last_week < -5 THEN 'down'
            ELSE 'flat' END AS trend
FROM w
ORDER BY kpi;
