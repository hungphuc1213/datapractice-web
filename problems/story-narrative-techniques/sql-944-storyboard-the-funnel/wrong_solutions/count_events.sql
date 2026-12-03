-- Expected verdict: WA
-- Bug: counts events instead of distinct users
-- Bug (vi): đếm sự kiện thay vì người dùng khác nhau
WITH s AS (
    SELECT funnel_step,
           CASE funnel_step WHEN 'open_app' THEN 1 WHEN 'pick_movie' THEN 2 WHEN 'pick_seat' THEN 3 ELSE 4 END AS step_no,
           COUNT(*) AS users
    FROM funnel_events
    GROUP BY funnel_step
),
c AS (
    SELECT funnel_step, step_no, users, LAG(users) OVER (ORDER BY step_no) AS prev_users
    FROM s
)
SELECT funnel_step, users,
       ROUND(users * 100.0 / prev_users, 2) AS step_conversion,
       prev_users - users AS lost_users
FROM c
ORDER BY step_no;
