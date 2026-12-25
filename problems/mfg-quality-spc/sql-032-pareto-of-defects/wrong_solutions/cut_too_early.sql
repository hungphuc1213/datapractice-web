-- Expected verdict: WA
-- Bug: tests the cumulative share including the row, so the type crossing 80% is lost
-- Bug (vi): xét tỷ trọng cộng dồn gồm cả dòng đó nên loại vượt mốc 80% bị bỏ ra
WITH c AS (SELECT defect_type, COUNT(*) AS cases FROM defects GROUP BY defect_type),
p AS (SELECT defect_type, cases, SUM(cases) OVER (ORDER BY cases DESC, defect_type) AS running, SUM(cases) OVER () AS total FROM c)
SELECT defect_type, cases, ROUND(cases * 100.0 / total, 1) AS share_pct, ROUND(running * 100.0 / total, 1) AS cumulative_pct,
       CASE WHEN running * 100.0 / total < 80 THEN 'Focus' ELSE 'Later' END AS priority
FROM p ORDER BY cases DESC, defect_type;
