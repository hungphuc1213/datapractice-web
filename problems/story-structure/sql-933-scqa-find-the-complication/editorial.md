## Approach

1. LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) brings the previous month onto the same row.
2. Filter to the latest month **after** the window function, otherwise LAG has no previous row to read.
3. Order the CASE from the most specific condition to the least specific.

## Reference query

```sql
WITH k AS (
    SELECT month_start, region, revenue, target,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) AS prev_revenue
    FROM monthly_kpi
)
SELECT region,
       ROUND(revenue * 100.0 / target, 2) AS attainment,
       ROUND((revenue - prev_revenue) * 100.0 / prev_revenue, 2) AS mom_change,
       CASE WHEN revenue * 100.0 / target < 95 AND revenue < prev_revenue THEN 'complication'
            WHEN revenue * 100.0 / target < 95 THEN 'watch'
            ELSE 'on track' END AS verdict
FROM k
WHERE month_start = (SELECT MAX(month_start) FROM monthly_kpi)
ORDER BY attainment, region;
```

## Common mistakes

- compares with the first month of the data instead of the previous month
- uses <= 95 instead of < 95

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
