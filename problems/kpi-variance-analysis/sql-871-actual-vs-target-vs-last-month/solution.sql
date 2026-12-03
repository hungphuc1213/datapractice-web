WITH r AS (
    SELECT month, region, revenue,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS last_month
    FROM monthly_revenue
)
SELECT r.region, r.revenue, t.target,
       ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
       ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
FROM r
JOIN targets t ON t.month = r.month AND t.region = r.region
WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
ORDER BY vs_target_pct DESC, r.region;
