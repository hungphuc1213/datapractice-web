## Approach

1. A pivot in SQL = one aggregate per output column, each with its own FILTER (or a `SUM(CASE WHEN … THEN amount END)`).
2. Wrap each column in COALESCE(…, 0) because an empty FILTER returns NULL.

## Reference query

```sql
SELECT
    category,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
    COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar,
    SUM(amount)                                                               AS q1_total
FROM sales
WHERE NOT returned
  AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
GROUP BY category
ORDER BY category;
```

## Common mistakes

- leaves NULL for a month without sales
- counts sales instead of summing the amount
- keeps returned sales

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
