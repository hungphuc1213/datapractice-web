-- Expected verdict: WA
-- Bug: keeps refunded orders in net_revenue
-- Bug (vi): giữ cả đơn hoàn tiền trong net_revenue
WITH c AS (
    SELECT channel,
           COUNT(*) AS orders,
           SUM(amount)  AS net_revenue,
           COUNT(*) FILTER (WHERE is_refunded) * 100.0 / COUNT(*) AS refund_rate
    FROM orders
    GROUP BY channel
)
SELECT channel, orders, net_revenue,
       ROUND(net_revenue * 100.0 / SUM(net_revenue) OVER (), 2) AS net_share,
       ROUND(refund_rate, 2) AS refund_rate
FROM c
ORDER BY net_revenue DESC, channel;
