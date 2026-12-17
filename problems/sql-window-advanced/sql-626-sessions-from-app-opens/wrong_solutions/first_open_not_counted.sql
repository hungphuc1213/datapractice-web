-- Expected verdict: WA
-- Bug: the first open (LAG is NULL) does not start a session
-- Bug (vi): lượt mở đầu tiên (LAG là NULL) không được tính là bắt đầu phiên
WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) > INTERVAL '30 minutes' THEN 1 ELSE 0 END AS new_session FROM app_opens)
SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / NULLIF(SUM(new_session), 0), 2) AS avg_opens_per_session
FROM f GROUP BY player_id ORDER BY player_id;
