SELECT e.employee_id, e.level, e.salary, ROUND(e.salary * 1.0 / r.midpoint, 2) AS compa_ratio,
       ROUND((e.salary - r.min_salary) * 100.0 / (r.max_salary - r.min_salary), 1) AS range_position_pct
FROM employees e JOIN salary_ranges r ON r.level = e.level WHERE e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9
ORDER BY compa_ratio, e.employee_id;
