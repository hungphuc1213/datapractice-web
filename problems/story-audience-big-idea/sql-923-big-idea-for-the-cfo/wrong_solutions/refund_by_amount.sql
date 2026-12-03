-- Expected verdict: WA
-- Bug: measures refund_rate in money instead of orders
-- Bug (vi): tính refund_rate theo tiền thay vì số đơn
WITH c AS (
    SELECT channel,
           COUNT(*) AS orders,
           SUM(amount) FILTER (WHERE NOT is_refunded) AS net_revenue,
           SUM(amount) FILTER (WHERE is_refunded) * 100.0 / SUM(amount) AS refund_rate
    FROM orders
    GROUP BY channel
)
SELECT channel, orders, net_revenue,
       ROUND(net_revenue * 100.0 / SUM(net_revenue) OVER (), 2) AS net_share,
       ROUND(refund_rate, 2) AS refund_rate
FROM c
ORDER BY net_revenue DESC, channel;
