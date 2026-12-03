-- Expected verdict: WA
-- Bug: divides the change by this week instead of last week
-- Bug (vi): chia mức thay đổi cho tuần này thay vì tuần trước
WITH w AS (
    SELECT store,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MAX(week_start) FROM store_weekly)) AS this_week,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MIN(week_start) FROM store_weekly)) AS last_week
    FROM store_weekly
    GROUP BY store
)
SELECT store, this_week, last_week, ROUND((this_week - last_week) * 100.0 / this_week, 2) AS change_pct
FROM w
ORDER BY change_pct DESC, store;
