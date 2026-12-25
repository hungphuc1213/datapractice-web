-- Expected verdict: WA
-- Bug: uses leave_date IS NULL: people who left since then disappear
-- Bug (vi): dùng leave_date IS NULL: người nghỉ sau đó bị biến mất
SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
FROM employees WHERE hire_date <= DATE '2025-12-31' AND leave_date IS NULL
GROUP BY department ORDER BY department;
