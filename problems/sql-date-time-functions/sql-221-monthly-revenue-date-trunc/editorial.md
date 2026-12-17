## Approach

1. Filter completed orders in WHERE.
2. `DATE_TRUNC('month', ordered_at)` keeps year and month and resets day and time.
3. Cast with `::date`, group by the same expression and sort by it.

## Reference query

```sql
SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    COUNT(*)                              AS orders,
    SUM(amount)                           AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY DATE_TRUNC('month', ordered_at)::date
ORDER BY month_start;
```

## Common mistakes

- counts cancelled orders too
- groups by EXTRACT(MONTH): the output is a month number, and the same month of two years would merge
- groups by day instead of by month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
