-- Expected verdict: WA
-- Bug: `< 30 minutes`: a gap of exactly 30 minutes starts a new session
-- Bug (vi): `< 30 phút`: khoảng đúng 30 phút bị tách phiên mới
WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) < INTERVAL '30 minutes' THEN 0 ELSE 1 END AS new_session FROM app_opens)
SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / SUM(new_session), 2) AS avg_opens_per_session
FROM f GROUP BY player_id ORDER BY player_id;
