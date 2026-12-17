## Approach

1. `PERCENTILE_CONT(p) WITHIN GROUP (ORDER BY col)` is an ordered-set aggregate: it works with GROUP BY like SUM.
2. CONT interpolates between neighbours; DISC returns the first actual value at or above p.
3. Cast the double-precision result to numeric before ROUND(…, 1).

## Reference query

```sql
SELECT
    city,
    COUNT(*) AS deliveries,
    ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS median_minutes,
    ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes,
    ROUND(AVG(minutes), 1)                                                     AS avg_minutes
FROM deliveries
GROUP BY city
ORDER BY city;
```

## Common mistakes

- PERCENTILE_DISC returns an existing value instead of interpolating
- uses the mean as the median
- orders minutes descending, so 0.9 becomes the 10th percentile

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
