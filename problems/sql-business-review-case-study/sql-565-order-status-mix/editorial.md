## Approach

1. `GROUP BY ROLLUP (city)` adds one total row computed on **all orders**, not on the city results.
2. Percentages per status with `COUNT(*) FILTER (WHERE status = …)`.
3. Label the total row with GROUPING() and sort it last.

## Reference query

```sql
SELECT
    CASE WHEN GROUPING(c.city) = 1 THEN 'All cities' ELSE c.city END                          AS city,
    COUNT(*)                                                                                  AS orders,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1)               AS delivered_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1)               AS cancelled_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'returned')  * 100.0 / COUNT(*), 1)               AS returned_pct,
    COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0)           AS lost_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY ROLLUP (c.city)
ORDER BY GROUPING(c.city), c.city;
```

## Common mistakes

- no ROLLUP: the total row is missing
- the total row averages the city percentages
- lost revenue counts cancelled orders only

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
