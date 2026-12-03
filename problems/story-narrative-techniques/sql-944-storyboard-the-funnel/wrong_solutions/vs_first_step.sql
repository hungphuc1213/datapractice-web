-- Expected verdict: WA
-- Bug: compares every step with the first step instead of the previous one
-- Bug (vi): so mọi bước với bước đầu thay vì bước liền trước
WITH s AS (
    SELECT funnel_step,
           CASE funnel_step WHEN 'open_app' THEN 1 WHEN 'pick_movie' THEN 2 WHEN 'pick_seat' THEN 3 ELSE 4 END AS step_no,
           COUNT(DISTINCT user_id) AS users
    FROM funnel_events
    GROUP BY funnel_step
),
c AS (
    SELECT funnel_step, step_no, users, CASE WHEN step_no = 1 THEN NULL ELSE FIRST_VALUE(users) OVER (ORDER BY step_no) END AS prev_users
    FROM s
)
SELECT funnel_step, users,
       ROUND(users * 100.0 / prev_users, 2) AS step_conversion,
       prev_users - users AS lost_users
FROM c
ORDER BY step_no;
