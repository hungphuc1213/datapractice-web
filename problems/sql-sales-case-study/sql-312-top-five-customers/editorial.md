## Approach

1. Join the four tables; filter completed orders in the JOIN or in WHERE.
2. After joining order lines an order appears once per line: count orders with `COUNT(DISTINCT o.order_id)`.
3. Group by the id (and the name to display it), sort, then `LIMIT 5`.

## Reference query

```sql
SELECT
    c.customer_id,
    c.full_name,
    COUNT(DISTINCT o.order_id)          AS orders,
    ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM customers c
JOIN orders o       ON o.customer_id = c.customer_id AND o.status = 'completed'
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
GROUP BY c.customer_id, c.full_name
ORDER BY revenue DESC, c.customer_id
LIMIT 5;
```

## Common mistakes

- groups by name, merging two customers called the same
- COUNT(*) counts order lines, not orders
- sorts ascending and returns the 5 smallest customers

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
