-- Expected verdict: WA
-- Bug: adds planned holidays to the sick rate
-- Bug (vi): cộng cả nghỉ phép vào tỷ lệ nghỉ ốm
WITH cal AS (SELECT d::date AS d FROM GENERATE_SERIES(DATE '2026-06-01', DATE '2026-06-30', INTERVAL '1 day') d WHERE EXTRACT(ISODOW FROM d) < 6),
x AS (
    SELECT a.employee_id, a.absence_id, cal.d FROM absences a JOIN cal ON cal.d BETWEEN a.start_date AND a.end_date
)
SELECT e.department, COUNT(DISTINCT e.employee_id) AS employees, COUNT(DISTINCT x.employee_id) AS persons_absent, COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) AS absent_days,
       ROUND(COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) * 100.0 / (COUNT(DISTINCT e.employee_id) * (SELECT COUNT(*) FROM cal)), 2) AS absence_rate_pct
FROM employees e LEFT JOIN x ON x.employee_id = e.employee_id GROUP BY e.department ORDER BY e.department;
