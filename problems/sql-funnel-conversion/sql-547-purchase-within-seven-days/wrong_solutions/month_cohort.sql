-- Expected verdict: WA
-- Bug: cohorts by month instead of by week
-- Bug (vi): chia cohort theo tháng thay vì theo tuần
WITH conv AS (SELECT DISTINCT u.user_id FROM users u JOIN events e ON e.user_id = u.user_id AND e.event = 'purchase' AND e.event_time < u.signup_date + 7)
SELECT DATE_TRUNC('month', u.signup_date)::date AS signup_week, COUNT(*) AS signups, COUNT(c.user_id) AS converted,
       ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1) AS conversion_7d
FROM users u LEFT JOIN conv c ON c.user_id = u.user_id GROUP BY 1 ORDER BY 1;
