## Approach

1. Aggregate completed orders per day in a CTE.
2. LEFT JOIN the traffic table to it so every day stays.
3. COALESCE missing counts to 0; leave AOV NULL when there are no orders (dividing by NULL gives NULL).
4. Multiply by 100.0 (not 100) so the division is not an integer division.

## Reference query

```sql
WITH done AS (
    SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv
    FROM orders
    WHERE status = 'completed'
    GROUP BY order_date
)
SELECT
    t.day,
    t.sessions,
    COALESCE(d.orders, 0) AS orders,
    COALESCE(d.gmv, 0) AS gmv,
    ROUND(d.gmv::numeric / d.orders, 0) AS aov,
    ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
FROM daily_traffic t
LEFT JOIN done d ON d.order_date = t.day
ORDER BY t.day;
```

## Common mistakes

- counts cancelled and returned orders too
- INNER JOIN drops the day without orders
- AOV divides GMV by sessions

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
