## Approach

1. Two conditions: already here, and not gone yet.
2. The brackets around the `OR` are essential.

## Reference query

```sql
SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
FROM employees WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')
GROUP BY department ORDER BY department;
```

## Common mistakes

- uses leave_date IS NULL: people who left since then disappear
- also counts people who joined later
- counts someone whose first day of absence is 31 December

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
