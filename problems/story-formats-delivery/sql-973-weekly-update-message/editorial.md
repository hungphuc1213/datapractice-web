## Approach

1. Anchor both windows on MAX(report_date) from a one-row CTE; subtracting an integer from a DATE moves it by days.
2. Two SUM(...) FILTER clauses build both weeks in one pass.
3. Use the unrounded expression in the CASE so rounding never moves a KPI across the threshold.

## Reference query

```sql
WITH r AS (SELECT MAX(report_date) AS last_day FROM kpi_daily),
w AS (
    SELECT k.kpi,
           SUM(k.amount) FILTER (WHERE k.report_date > r.last_day - 7) AS this_week,
           SUM(k.amount) FILTER (WHERE k.report_date <= r.last_day - 7 AND k.report_date > r.last_day - 14) AS last_week
    FROM kpi_daily k
    CROSS JOIN r
    GROUP BY k.kpi
)
SELECT kpi, this_week, last_week,
       ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct,
       CASE WHEN (this_week - last_week) * 100.0 / last_week >= 5 THEN 'up'
            WHEN (this_week - last_week) * 100.0 / last_week <= -5 THEN 'down'
            ELSE 'flat' END AS trend
FROM w
ORDER BY kpi;
```

## Common mistakes

- builds 8-day windows (off by one on the dates)
- uses > 5 / < −5, so exactly ±5 % counts as flat

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
