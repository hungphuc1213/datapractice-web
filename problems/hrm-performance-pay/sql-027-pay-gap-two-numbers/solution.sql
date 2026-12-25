SELECT COALESCE(level, 'All levels') AS level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men,
       ROUND(AVG(salary) FILTER (WHERE gender = 'F'), 0) AS avg_women, ROUND(AVG(salary) FILTER (WHERE gender = 'M'), 0) AS avg_men,
       ROUND((AVG(salary) FILTER (WHERE gender = 'M') - AVG(salary) FILTER (WHERE gender = 'F')) * 100.0 / AVG(salary) FILTER (WHERE gender = 'M'), 1) AS gap_pct
FROM employees GROUP BY GROUPING SETS ((level), ()) ORDER BY GROUPING(level), level;
