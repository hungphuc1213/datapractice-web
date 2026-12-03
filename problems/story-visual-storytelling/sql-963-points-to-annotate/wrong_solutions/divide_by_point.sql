-- Expected verdict: WA
-- Bug: divides by the point's own sign-ups instead of the average
-- Bug (vi): chia cho chính số đăng ký của điểm thay vì trung bình
WITH a AS (SELECT AVG(signups) AS avg_signups FROM daily_signups),
pts AS (
    (SELECT 'peak' AS marker, signup_date, signups FROM daily_signups ORDER BY signups DESC, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'trough', signup_date, signups FROM daily_signups ORDER BY signups, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'latest', signup_date, signups FROM daily_signups ORDER BY signup_date DESC LIMIT 1)
)
SELECT p.marker, p.signup_date, p.signups, ROUND((p.signups - a.avg_signups) * 100.0 / p.signups, 2) AS vs_avg_pct
FROM pts p
CROSS JOIN a
ORDER BY p.signup_date;
