## Approach

1. The test is about completed orders: `NOT EXISTS (completed order of this customer)` (or an anti-join).
2. To count cancelled orders, LEFT JOIN with the status condition **in the ON clause** so customers without orders stay.
3. `COUNT(o.order_id)` gives 0 for them; `COUNT(*)` would give 1.

## Reference query

```sql
SELECT
    c.customer_id,
    c.full_name,
    c.city,
    COUNT(o.order_id) AS cancelled_orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
WHERE NOT EXISTS (
    SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed'
)
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY c.customer_id;
```

## Common mistakes

- keeps only customers with no order at all (forgets the cancelled-only ones)
- lists everyone who has a cancelled order, even if they also completed one
- COUNT(*) gives 1 for customers without any order

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
