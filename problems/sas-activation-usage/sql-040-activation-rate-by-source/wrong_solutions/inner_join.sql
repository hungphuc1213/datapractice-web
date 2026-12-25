-- Expected verdict: WA
-- Bug: loses the users who never did anything
-- Bug (vi): làm mất những người chưa từng làm gì
WITH mature AS (SELECT * FROM users WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'),
a AS (
    SELECT u.user_id, u.source,
           COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate') AND e.event_at < u.signed_up_at + INTERVAL '7 days') AS steps
    FROM mature u JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
)
SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
FROM a GROUP BY source ORDER BY source;
