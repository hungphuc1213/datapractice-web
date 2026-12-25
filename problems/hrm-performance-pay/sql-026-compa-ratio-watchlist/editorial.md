## Approach

1. Join the range by level.
2. Filter with the unrounded ratio, round only in the output.

## Reference query

```sql
SELECT e.employee_id, e.level, e.salary, ROUND(e.salary * 1.0 / r.midpoint, 2) AS compa_ratio,
       ROUND((e.salary - r.min_salary) * 100.0 / (r.max_salary - r.min_salary), 1) AS range_position_pct
FROM employees e JOIN salary_ranges r ON r.level = e.level WHERE e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9
ORDER BY compa_ratio, e.employee_id;
```

## Common mistakes

- measures the position from 0 instead of from the minimum
- compares with the average of the company: every junior looks underpaid

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
