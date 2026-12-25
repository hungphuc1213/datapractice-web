-- Expected verdict: WA
-- Bug: forgets the square root, so every split looks fine
-- Bug (vi): quên căn bậc hai nên cách chia nào trông cũng ổn
WITH g AS (
    SELECT experiment, SUM(visitors) FILTER (WHERE variant = 'A') AS visitors_a, SUM(visitors) FILTER (WHERE variant = 'B') AS visitors_b, SUM(visitors) AS n
    FROM experiment_groups GROUP BY experiment
), z AS (SELECT *, ROUND((visitors_b - n / 2.0) / (n * 0.25), 2) AS z FROM g)
SELECT experiment, visitors_a, visitors_b, z AS z_score, CASE WHEN ABS(z) > 3 THEN 'Broken split' ELSE 'OK' END AS status
FROM z ORDER BY experiment;
