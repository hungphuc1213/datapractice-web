WITH d AS (SELECT plan, activity_date, COUNT(DISTINCT user_id) AS dau FROM activity GROUP BY plan, activity_date),
m AS (SELECT plan, COUNT(DISTINCT user_id) AS mau FROM activity GROUP BY plan)
SELECT m.plan, m.mau, ROUND(SUM(d.dau) / 30.0, 2) AS avg_dau, ROUND(SUM(d.dau) / 30.0 / m.mau * 100, 1) AS stickiness_pct
FROM m JOIN d ON d.plan = m.plan GROUP BY m.plan, m.mau ORDER BY stickiness_pct DESC, m.plan;
