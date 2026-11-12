-- Expected verdict: WA
-- Bug: No COALESCE when computing variance -> NULL
SELECT COALESCE(b.department, a.department) AS department, COALESCE(b.budget, 0) AS budget,
       COALESCE(a.actual_spend, 0) AS actual_spend, a.actual_spend - b.budget AS variance
FROM dept_budget b
FULL JOIN dept_actual a ON b.department = a.department;
