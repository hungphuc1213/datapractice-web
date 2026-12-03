-- Expected verdict: WA
-- Bug: d30 counts any activity within 30 days
-- Bug (vi): d30 tính mọi hoạt động trong vòng 30 ngày
WITH f AS (SELECT s.user_id, DATE_TRUNC('month', s.signup_date)::date AS cohort_month, BOOL_OR(a.active_date = s.signup_date + 1) AS r1,
                  BOOL_OR(a.active_date = s.signup_date + 7) AS r7, BOOL_OR(a.active_date BETWEEN s.signup_date + 1 AND s.signup_date + 30) AS r30
           FROM signups s LEFT JOIN activity a ON a.user_id = s.user_id GROUP BY s.user_id, s.signup_date)
SELECT cohort_month, COUNT(*) AS users, ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
       ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7, ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
FROM f GROUP BY cohort_month ORDER BY cohort_month;
