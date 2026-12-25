## Approach

1. Bring `refunds` to one row per order first, otherwise the join multiplies the orders.
2. GMV sums every order; put the `cancelled` condition inside a `CASE`, not in `WHERE`.
3. `COALESCE` turns a missing refund into 0.

## Reference query

```sql
WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
SELECT o.channel, SUM(o.gross_amount) AS gmv,
       SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) AS net_revenue,
       ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
FROM orders o LEFT JOIN r ON r.order_id = o.order_id
GROUP BY o.channel ORDER BY gmv DESC, o.channel;
```

## Common mistakes

- joins refunds row by row, so an order with two refunds is counted twice
- leaves cancelled orders out of GMV

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
