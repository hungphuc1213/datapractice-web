SELECT
    COALESCE(b.department, a.department)                  AS department,
    COALESCE(b.budget, 0)                                 AS budget,
    COALESCE(a.actual_spend, 0)                           AS actual_spend,
    COALESCE(a.actual_spend, 0) - COALESCE(b.budget, 0)   AS variance
FROM dept_budget b
FULL JOIN dept_actual a
    ON b.department = a.department;
