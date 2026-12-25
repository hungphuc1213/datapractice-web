## Approach

1. Subtracting two dates gives whole days.
2. `GREATEST(x, 1)` and `GREATEST(x, 0)` set the lower limits.

## Reference query

```sql
WITH s AS (
    SELECT s.procedure, b.expected_days, GREATEST(s.discharged_on - s.admitted_on, 1) AS los
    FROM stays s JOIN benchmarks b ON b.procedure = s.procedure WHERE s.discharged_on IS NOT NULL
)
SELECT procedure, COUNT(*) AS stays, ROUND(AVG(los), 2) AS alos, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY los)::numeric, 1) AS median_los, expected_days,
       COUNT(*) FILTER (WHERE los > 2 * expected_days) AS long_stays, SUM(GREATEST(los - expected_days, 0)) AS excess_days
FROM s GROUP BY procedure, expected_days ORDER BY excess_days DESC, procedure;
```

## Common mistakes

- counts same-day stays as 0 days
- lets short stays cancel out the long ones

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
