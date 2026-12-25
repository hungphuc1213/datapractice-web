## Approach

1. `GENERATE_SERIES` creates the calendar of June; keep Monday to Friday.
2. Joining the periods to the calendar turns them into single days.
3. `LEFT JOIN` from the employees keeps the denominator complete.

## Reference query

```sql
WITH cal AS (SELECT d::date AS d FROM GENERATE_SERIES(DATE '2026-06-01', DATE '2026-06-30', INTERVAL '1 day') d WHERE EXTRACT(ISODOW FROM d) < 6),
x AS (
    SELECT a.employee_id, a.absence_id, cal.d FROM absences a JOIN cal ON cal.d BETWEEN a.start_date AND a.end_date WHERE a.kind = 'sick'
)
SELECT e.department, COUNT(DISTINCT e.employee_id) AS employees, COUNT(DISTINCT x.employee_id) AS persons_absent, COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) AS absent_days,
       ROUND(COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) * 100.0 / (COUNT(DISTINCT e.employee_id) * (SELECT COUNT(*) FROM cal)), 2) AS absence_rate_pct
FROM employees e LEFT JOIN x ON x.employee_id = e.employee_id GROUP BY e.department ORDER BY e.department;
```

## Common mistakes

- counts Saturdays and Sundays as absence
- adds planned holidays to the sick rate
- attributes the whole period to June, also the days in May and July

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
