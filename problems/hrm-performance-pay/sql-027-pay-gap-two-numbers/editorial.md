## Approach

1. `GROUPING SETS ((level), ())` adds a total row that is calculated from the raw rows.
2. `FILTER` separates women and men.
3. `GROUPING(level)` is 1 for the total row: use it for the order.

## Reference query

```sql
SELECT COALESCE(level, 'All levels') AS level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men,
       ROUND(AVG(salary) FILTER (WHERE gender = 'F'), 0) AS avg_women, ROUND(AVG(salary) FILTER (WHERE gender = 'M'), 0) AS avg_men,
       ROUND((AVG(salary) FILTER (WHERE gender = 'M') - AVG(salary) FILTER (WHERE gender = 'F')) * 100.0 / AVG(salary) FILTER (WHERE gender = 'M'), 1) AS gap_pct
FROM employees GROUP BY GROUPING SETS ((level), ()) ORDER BY GROUPING(level), level;
```

## Common mistakes

- divides by the average of women
- averages the level averages in the last row and hides who holds the senior jobs

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
