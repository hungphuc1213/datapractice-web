## Approach

1. Aggregate to one row per month in a CTE.
2. `LAG(revenue)` gives the previous month for MoM.
3. Running total with `SUM() OVER (PARTITION BY year ORDER BY month)` restarts every year.

## Reference query

```sql
WITH m AS (
    SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue
    FROM orders
    WHERE status = 'delivered'
    GROUP BY 1
)
SELECT
    month_start,
    revenue,
    ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0
          / LAG(revenue) OVER (ORDER BY month_start), 1)                           AS mom_pct,
    SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue
FROM m
ORDER BY month_start;
```

## Common mistakes

- the running total does not restart in January
- divides the change by the current month
- counts cancelled and returned orders as revenue

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
