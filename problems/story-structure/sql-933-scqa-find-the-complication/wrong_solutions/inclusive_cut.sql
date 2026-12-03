-- Expected verdict: WA
-- Bug: uses <= 95 instead of < 95
-- Bug (vi): dùng <= 95 thay vì < 95
WITH k AS (
    SELECT month_start, region, revenue, target,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) AS prev_revenue
    FROM monthly_kpi
)
SELECT region,
       ROUND(revenue * 100.0 / target, 2) AS attainment,
       ROUND((revenue - prev_revenue) * 100.0 / prev_revenue, 2) AS mom_change,
       CASE WHEN revenue * 100.0 / target <= 95 AND revenue < prev_revenue THEN 'complication'
            WHEN revenue * 100.0 / target <= 95 THEN 'watch'
            ELSE 'on track' END AS verdict
FROM k
WHERE month_start = (SELECT MAX(month_start) FROM monthly_kpi)
ORDER BY attainment, region;
