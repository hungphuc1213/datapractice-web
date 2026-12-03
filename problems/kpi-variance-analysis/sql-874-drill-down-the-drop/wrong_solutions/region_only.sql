-- Expected verdict: WA
-- Bug: only looks at the region dimension
-- Bug (vi): chỉ xem chiều region
WITH agg AS (SELECT 'region' AS dimension, region AS value, SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
                    SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week FROM weekly_sales GROUP BY region)
SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change, ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
FROM agg ORDER BY change, dimension, value LIMIT 3;
