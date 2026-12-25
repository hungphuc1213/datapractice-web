-- Expected verdict: WA
-- Bug: averages only the days with activity: weekends disappear
-- Bug (vi): chỉ lấy trung bình những ngày có hoạt động: cuối tuần biến mất
WITH d AS (SELECT plan, activity_date, COUNT(DISTINCT user_id) AS dau FROM activity GROUP BY plan, activity_date),
m AS (SELECT plan, COUNT(DISTINCT user_id) AS mau FROM activity GROUP BY plan)
SELECT m.plan, m.mau, ROUND(AVG(d.dau), 2) AS avg_dau, ROUND(AVG(d.dau) / m.mau * 100, 1) AS stickiness_pct
FROM m JOIN d ON d.plan = m.plan GROUP BY m.plan, m.mau ORDER BY stickiness_pct DESC, m.plan;
