-- Expected verdict: WA
-- Bug: LEFT JOIN -> departments that only have spend are lost
SELECT b.department, b.budget, COALESCE(a.actual_spend, 0) AS actual_spend,
       COALESCE(a.actual_spend, 0) - b.budget AS variance
FROM dept_budget b
LEFT JOIN dept_actual a ON b.department = a.department;
