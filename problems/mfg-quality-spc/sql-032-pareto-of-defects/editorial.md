## Approach

1. Count first, then a running total in descending order.
2. running − cases is the share before the row.

## Reference query

```sql
WITH c AS (SELECT defect_type, COUNT(*) AS cases FROM defects GROUP BY defect_type),
p AS (SELECT defect_type, cases, SUM(cases) OVER (ORDER BY cases DESC, defect_type) AS running, SUM(cases) OVER () AS total FROM c)
SELECT defect_type, cases, ROUND(cases * 100.0 / total, 1) AS share_pct, ROUND(running * 100.0 / total, 1) AS cumulative_pct,
       CASE WHEN (running - cases) * 100.0 / total < 80 THEN 'Focus' ELSE 'Later' END AS priority
FROM p ORDER BY cases DESC, defect_type;
```

## Common mistakes

- tests the cumulative share including the row, so the type crossing 80% is lost
- accumulates in alphabetical order

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
