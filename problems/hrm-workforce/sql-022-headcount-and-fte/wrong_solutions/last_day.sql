-- Expected verdict: WA
-- Bug: counts someone whose first day of absence is 31 December
-- Bug (vi): đếm cả người có ngày nghỉ đầu tiên là 31/12
SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
FROM employees WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date >= DATE '2025-12-31')
GROUP BY department ORDER BY department;
