## Approach

1. Join every month to the subscriptions active on its first day (LEFT JOIN with a date-range condition).
2. `end_date IS NULL OR end_date > month_start` keeps still-active subscriptions.
3. Count churn with `COUNT(*) FILTER (WHERE end_date < month_start + INTERVAL '1 month')`.
4. Divide with NULLIF(…, 0) to avoid division by zero.

## Reference query

```sql
SELECT
    m.month_start,
    COUNT(s.sub_id) AS active_subs,
    COALESCE(SUM(s.monthly_price), 0) AS mrr,
    COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
    ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
    ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
FROM months m
LEFT JOIN subscriptions s
       ON s.start_date <= m.month_start
      AND (s.end_date IS NULL OR s.end_date > m.month_start)
GROUP BY m.month_start
ORDER BY m.month_start;
```

## Common mistakes

- `end_date > month_start` without `IS NULL`: still-active subscriptions disappear
- treats the end date as still active (`end_date >= month_start`)
- churn denominator also counts subscriptions that start during the month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
