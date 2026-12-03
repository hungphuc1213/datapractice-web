-- Expected verdict: WA
-- Bug: ranks by % change instead of the đồng change
-- Bug (vi): xếp hạng theo % thay đổi thay vì số tiền thay đổi
WITH unpivoted AS (SELECT week, 'region' AS dimension, region AS value, revenue FROM weekly_sales UNION ALL SELECT week, 'channel', channel, revenue FROM weekly_sales
              UNION ALL SELECT week, 'category', category, revenue FROM weekly_sales),
     agg AS (SELECT dimension, value, SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
                    SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week FROM unpivoted GROUP BY dimension, value)
SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change, ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
FROM agg ORDER BY change_pct, dimension, value LIMIT 3;
