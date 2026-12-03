-- Expected verdict: WA
-- Bug: user_cr counts purchasing sessions, not distinct buyers
-- Bug (vi): user_cr đếm số phiên mua, không phải số người mua
SELECT session_date, COUNT(*) AS sessions, COUNT(DISTINCT user_id) AS users,
       ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
       ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(DISTINCT user_id), 2) AS user_cr
FROM app_sessions GROUP BY session_date ORDER BY session_date;
