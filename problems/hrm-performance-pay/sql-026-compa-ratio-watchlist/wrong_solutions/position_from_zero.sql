-- Expected verdict: WA
-- Bug: measures the position from 0 instead of from the minimum
-- Bug (vi): đo vị trí từ 0 thay vì từ mức tối thiểu
SELECT e.employee_id, e.level, e.salary, ROUND(e.salary * 1.0 / r.midpoint, 2) AS compa_ratio,
       ROUND(e.salary * 100.0 / r.max_salary, 1) AS range_position_pct
FROM employees e JOIN salary_ranges r ON r.level = e.level WHERE e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9
ORDER BY compa_ratio, e.employee_id;
