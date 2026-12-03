-- Expected verdict: WA
-- Bug: LAG without PARTITION BY region compares with another region
-- Bug (vi): LAG thiếu PARTITION BY region nên so với vùng khác
WITH r AS (SELECT month, region, revenue, LAG(revenue) OVER (ORDER BY month, region) AS last_month FROM monthly_revenue)
SELECT r.region, r.revenue, t.target, ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
       ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
FROM r JOIN targets t ON t.month = r.month AND t.region = r.region WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
ORDER BY vs_target_pct DESC, r.region;
