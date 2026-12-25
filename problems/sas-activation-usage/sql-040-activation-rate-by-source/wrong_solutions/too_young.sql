-- Expected verdict: WA
-- Bug: includes users who signed up yesterday and had no time to activate
-- Bug (vi): tính cả người mới đăng ký hôm qua, chưa kịp dùng
WITH mature AS (SELECT * FROM users),
a AS (
    SELECT u.user_id, u.source,
           COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate') AND e.event_at < u.signed_up_at + INTERVAL '7 days') AS steps
    FROM mature u LEFT JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
)
SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
FROM a GROUP BY source ORDER BY source;
