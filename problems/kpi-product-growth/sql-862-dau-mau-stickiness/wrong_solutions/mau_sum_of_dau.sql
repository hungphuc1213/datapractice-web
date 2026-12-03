-- Expected verdict: WA
-- Bug: MAU sums the daily users (a user active on 5 days counts 5 times)
-- Bug (vi): MAU cộng dồn người dùng từng ngày (người hoạt động 5 ngày bị tính 5 lần)
WITH daily AS (SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(DISTINCT user_id) AS dau FROM events GROUP BY 1, 2)
SELECT month, ROUND(AVG(dau), 2) AS avg_dau, SUM(dau) AS mau, ROUND(AVG(dau) * 100 / SUM(dau), 2) AS stickiness
FROM daily GROUP BY month ORDER BY month;
