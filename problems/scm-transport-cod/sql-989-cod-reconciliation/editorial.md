## Approach

1. Sum the transfers per order before joining.
2. `LEFT JOIN` from deliveries keeps the unpaid orders.
3. An order is open when paid < due, with missing transfers counted as 0.

## Reference query

```sql
WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.paid, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.paid, 0)) AS outstanding,
       COUNT(*) FILTER (WHERE COALESCE(r.paid, 0) < d.cod_amount) AS open_orders
FROM deliveries d LEFT JOIN r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
```

## Common mistakes

- joins transfers row by row: an order paid in two parts owes its amount twice
- loses the orders that were never paid, the real problem
- claims cash for returned parcels

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
