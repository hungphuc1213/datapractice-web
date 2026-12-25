-- Expected verdict: WA
-- Bug: accepts events of any age: old users look better every week
-- Bug (vi): chấp nhận sự kiện ở bất kỳ thời điểm nào: người dùng cũ mỗi tuần lại đẹp hơn
WITH mature AS (SELECT * FROM users WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'),
a AS (
    SELECT u.user_id, u.source,
           COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate')) AS steps
    FROM mature u LEFT JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
)
SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
FROM a GROUP BY source ORDER BY source;
