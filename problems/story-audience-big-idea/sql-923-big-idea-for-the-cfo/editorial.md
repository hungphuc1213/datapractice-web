## Approach

1. Aggregate once per channel; FILTER keeps refunded orders out of the revenue but in the order count.
2. A window SUM(...) OVER () over the aggregated rows gives each channel's share.

## Reference query

```sql
WITH c AS (
    SELECT channel,
           COUNT(*) AS orders,
           SUM(amount) FILTER (WHERE NOT is_refunded) AS net_revenue,
           COUNT(*) FILTER (WHERE is_refunded) * 100.0 / COUNT(*) AS refund_rate
    FROM orders
    GROUP BY channel
)
SELECT channel, orders, net_revenue,
       ROUND(net_revenue * 100.0 / SUM(net_revenue) OVER (), 2) AS net_share,
       ROUND(refund_rate, 2) AS refund_rate
FROM c
ORDER BY net_revenue DESC, channel;
```

## Common mistakes

- keeps refunded orders in net_revenue
- measures refund_rate in money instead of orders

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
