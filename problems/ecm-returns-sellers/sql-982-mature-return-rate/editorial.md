## Approach

1. Choose the population first: orders whose return window is closed.
2. Put the 30-day limit in the `ON` clause, so orders without a valid return stay in the denominator.
3. Use `COUNT(DISTINCT …)` on both sides.

## Reference query

```sql
SELECT o.category, COUNT(DISTINCT o.order_id) AS delivered_orders, COUNT(DISTINCT r.order_id) AS returned_orders,
       ROUND(COUNT(DISTINCT r.order_id) * 100.0 / COUNT(DISTINCT o.order_id), 2) AS return_rate_pct
FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id AND r.return_date <= o.delivered_date + 30
WHERE o.delivered_date <= DATE '2026-05-31' GROUP BY o.category ORDER BY return_rate_pct DESC, o.category;
```

## Common mistakes

- includes June deliveries whose return window is still open
- counts return parcels, so an order in two parcels counts twice
- also counts returns after day 30

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
