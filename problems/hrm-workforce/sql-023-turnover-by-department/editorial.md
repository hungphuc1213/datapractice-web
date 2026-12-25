## Approach

1. Four conditional counts in one pass.
2. Divide by the average headcount.
3. Show the number of departures next to the rate.

## Reference query

```sql
WITH d AS (
    SELECT department,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-01-01' AND (leave_date IS NULL OR leave_date > DATE '2025-01-01')) AS hc_start,
           COUNT(*) FILTER (WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')) AS hc_end,
           COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31') AS leavers,
           COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31' AND reason = 'resigned') AS voluntary
    FROM employees GROUP BY department
)
SELECT department, hc_start, hc_end, leavers, ROUND(leavers * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS turnover_pct,
       ROUND(voluntary * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS voluntary_pct
FROM d ORDER BY department;
```

## Common mistakes

- divides by the staff at the end of the year instead of the average
- counts the departures of every year

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
