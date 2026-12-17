-- Expected verdict: WA
-- Bug: LAG without PARTITION BY compares with another player's open
-- Bug (vi): LAG không có PARTITION BY so với lượt mở của người khác
WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (ORDER BY opened_at) <= INTERVAL '30 minutes' THEN 0 ELSE 1 END AS new_session FROM app_opens)
SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / SUM(new_session), 2) AS avg_opens_per_session
FROM f GROUP BY player_id ORDER BY player_id;
