-- Expected verdict: WA
-- Bug: keeps NULL as the source instead of 'Unknown'
-- Bug (vi): để source NULL thay vì 'Unknown'
WITH b AS (SELECT source, NULLIF(REPLACE(TRIM(budget), ',', ''), '')::numeric AS budget_vnd FROM leads)
SELECT source, COUNT(*) AS leads, COUNT(budget_vnd) AS with_budget, ROUND(AVG(budget_vnd), 0) AS avg_budget
FROM b GROUP BY source ORDER BY source;
