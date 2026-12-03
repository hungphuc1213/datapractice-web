-- Expected verdict: WA
-- Bug: DAU counts events, not distinct users
-- Bug (vi): DAU đếm sự kiện, không phải người dùng không trùng
WITH daily AS (SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(*) AS dau FROM events GROUP BY 1, 2),
     monthly AS (SELECT DATE_TRUNC('month', event_date)::date AS month, COUNT(DISTINCT user_id) AS mau FROM events GROUP BY 1)
SELECT d.month, ROUND(AVG(d.dau), 2) AS avg_dau, m.mau, ROUND(AVG(d.dau) * 100 / m.mau, 2) AS stickiness
FROM daily d JOIN monthly m USING (month) GROUP BY d.month, m.mau ORDER BY d.month;
