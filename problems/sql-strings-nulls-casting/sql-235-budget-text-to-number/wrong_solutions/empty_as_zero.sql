-- Expected verdict: WA
-- Bug: treats an empty budget as 0, which pulls the average down
-- Bug (vi): coi ngân sách rỗng là 0, kéo trung bình xuống
WITH b AS (SELECT COALESCE(source, 'Unknown') AS source,
                  COALESCE(NULLIF(REPLACE(TRIM(budget), ',', ''), ''), '0')::numeric AS budget_vnd FROM leads)
SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
FROM b GROUP BY source ORDER BY source;
