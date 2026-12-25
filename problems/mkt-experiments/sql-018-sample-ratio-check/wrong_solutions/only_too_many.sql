-- Expected verdict: WA
-- Bug: tests z > 3 only: a group B that is too small is not noticed
-- Bug (vi): chỉ xét z > 3: không phát hiện nhóm B quá nhỏ
WITH g AS (
    SELECT experiment, SUM(visitors) FILTER (WHERE variant = 'A') AS visitors_a, SUM(visitors) FILTER (WHERE variant = 'B') AS visitors_b, SUM(visitors) AS n
    FROM experiment_groups GROUP BY experiment
), z AS (SELECT *, ROUND((visitors_b - n / 2.0) / SQRT(n * 0.25), 2) AS z FROM g)
SELECT experiment, visitors_a, visitors_b, z AS z_score, CASE WHEN z > 3 THEN 'Broken split' ELSE 'OK' END AS status
FROM z ORDER BY experiment;
