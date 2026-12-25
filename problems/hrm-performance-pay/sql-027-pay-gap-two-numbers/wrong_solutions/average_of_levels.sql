-- Expected verdict: WA
-- Bug: averages the level averages in the last row and hides who holds the senior jobs
-- Bug (vi): lấy trung bình các cấp bậc ở dòng cuối nên che mất việc ai giữ vị trí senior
WITH l AS (SELECT level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men, AVG(salary) FILTER (WHERE gender = 'F') AS f, AVG(salary) FILTER (WHERE gender = 'M') AS m FROM employees GROUP BY level),
u AS (SELECT 0 AS k, * FROM l UNION ALL SELECT 1, 'All levels', SUM(women), SUM(men), AVG(f), AVG(m) FROM l)
SELECT level, women, men, ROUND(f, 0) AS avg_women, ROUND(m, 0) AS avg_men, ROUND((m - f) * 100.0 / m, 1) AS gap_pct FROM u ORDER BY k, level;
