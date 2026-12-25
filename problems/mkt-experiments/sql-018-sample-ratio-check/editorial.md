## Approach

1. Bring A and B into one row with `FILTER`.
2. Half of the total is the expected size.
3. `ABS` catches both directions.

## Reference query

```sql
WITH g AS (
    SELECT experiment, SUM(visitors) FILTER (WHERE variant = 'A') AS visitors_a, SUM(visitors) FILTER (WHERE variant = 'B') AS visitors_b, SUM(visitors) AS n
    FROM experiment_groups GROUP BY experiment
), z AS (SELECT *, ROUND((visitors_b - n / 2.0) / SQRT(n * 0.25), 2) AS z FROM g)
SELECT experiment, visitors_a, visitors_b, z AS z_score, CASE WHEN ABS(z) > 3 THEN 'Broken split' ELSE 'OK' END AS status
FROM z ORDER BY experiment;
```

## Common mistakes

- tests z > 3 only: a group B that is too small is not noticed
- forgets the square root, so every split looks fine

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
