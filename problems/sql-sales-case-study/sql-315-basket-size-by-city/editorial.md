## Approach

1. Join orders → customers (city) and orders → order_items (lines).
2. Units per order = SUM(quantity) / COUNT(DISTINCT order_id); lines per order = COUNT(*) / COUNT(DISTINCT order_id).
3. Cast to numeric before dividing.

## Reference query

```sql
SELECT
    c.city,
    COUNT(DISTINCT o.order_id)                                       AS orders,
    ROUND(SUM(oi.quantity)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_units,
    ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2)         AS avg_lines
FROM orders o
JOIN customers c    ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'completed'
GROUP BY c.city
ORDER BY c.city;
```

## Common mistakes

- AVG(quantity) is units per line, not per order
- integer division drops the decimals
- keeps cancelled orders

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
