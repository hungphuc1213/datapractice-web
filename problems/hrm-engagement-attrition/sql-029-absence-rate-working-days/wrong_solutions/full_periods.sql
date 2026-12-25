-- Expected verdict: WA
-- Bug: attributes the whole period to June, also the days in May and July
-- Bug (vi): ghi cả đợt vắng vào tháng 6, kể cả ngày thuộc tháng 5 và 7
WITH cal AS (SELECT d::date AS d FROM GENERATE_SERIES(DATE '2026-05-01', DATE '2026-07-31', INTERVAL '1 day') d WHERE EXTRACT(ISODOW FROM d) < 6),
x AS (
    SELECT a.employee_id, a.absence_id, cal.d FROM absences a JOIN cal ON cal.d BETWEEN a.start_date AND a.end_date WHERE a.kind = 'sick'
)
SELECT e.department, COUNT(DISTINCT e.employee_id) AS employees, COUNT(DISTINCT x.employee_id) AS persons_absent, COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) AS absent_days,
       ROUND(COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) * 100.0 / (COUNT(DISTINCT e.employee_id) * 22), 2) AS absence_rate_pct
FROM employees e LEFT JOIN x ON x.employee_id = e.employee_id GROUP BY e.department ORDER BY e.department;
