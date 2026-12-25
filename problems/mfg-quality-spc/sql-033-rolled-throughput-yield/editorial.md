## Approach

1. Look at `attempt = 1` only.
2. SQL has no PRODUCT: use `EXP(SUM(LN(x)))`.
3. Rank the steps inside each model for the weakest one.

## Reference query

```sql
WITH s AS (
    SELECT model, step, COUNT(*) FILTER (WHERE attempt = 1 AND result = 'pass') * 1.0 / COUNT(*) FILTER (WHERE attempt = 1) AS fpy
    FROM inspections GROUP BY model, step
), w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY model ORDER BY fpy, step) AS rn FROM s)
SELECT model, ROUND(EXP(SUM(LN(fpy))) * 100, 1) AS rty_pct, MAX(step) FILTER (WHERE rn = 1) AS weakest_step, ROUND(MIN(fpy) * 100, 1) AS weakest_fpy_pct
FROM w GROUP BY model ORDER BY model;
```

## Common mistakes

- divides passes by all checks, rework included
- averages the three yields instead of multiplying them

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
