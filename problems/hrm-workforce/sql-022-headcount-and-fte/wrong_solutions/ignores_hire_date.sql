-- Expected verdict: WA
-- Bug: also counts people who joined later
-- Bug (vi): đếm cả người vào làm sau đó
SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
FROM employees WHERE (leave_date IS NULL OR leave_date > DATE '2025-12-31')
GROUP BY department ORDER BY department;
