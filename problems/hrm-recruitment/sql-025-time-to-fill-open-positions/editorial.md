## Approach

1. `PERCENTILE_CONT(0.5)` ignores NULL.
2. `COUNT(accepted_on)` counts the filled positions.
3. `FILTER` restricts the maximum to open ones.

## Reference query

```sql
SELECT department, COUNT(accepted_on) AS filled, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY accepted_on - opened_on)::numeric, 1) AS median_days_to_fill,
       COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
FROM positions GROUP BY department ORDER BY department;
```

## Common mistakes

- uses the average: one position of 170 days decides everything
- counts open positions as if they were filled on 30 June

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
