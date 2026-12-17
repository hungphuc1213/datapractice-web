-- Expected verdict: WA
-- Bug: with_budget counts every lead
-- Bug (vi): with_budget đếm mọi lead
WITH b AS (SELECT COALESCE(source, 'Unknown') AS source, NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric AS budget_vnd FROM leads)
SELECT source, COUNT(*) AS leads, COUNT(*) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
FROM b GROUP BY source ORDER BY source;
