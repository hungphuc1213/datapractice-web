## Approach

1. Compute last month's revenue with LAG partitioned by region **before** filtering to the latest month (WHERE runs before window functions).
2. Join the targets on month and region.
3. A variance in % always divides by the reference value (target, last month).

## Reference query

```sql
WITH r AS (
    SELECT month, region, revenue,
           LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS last_month
    FROM monthly_revenue
)
SELECT r.region, r.revenue, t.target,
       ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
       ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
FROM r
JOIN targets t ON t.month = r.month AND t.region = r.region
WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
ORDER BY vs_target_pct DESC, r.region;
```

## Common mistakes

- LAG without PARTITION BY region compares with another region
- divides the gap by the revenue instead of the target

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
