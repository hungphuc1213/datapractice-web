WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
SELECT o.channel, SUM(o.gross_amount) AS gmv,
       SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) AS net_revenue,
       ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
FROM orders o LEFT JOIN r ON r.order_id = o.order_id
GROUP BY o.channel ORDER BY gmv DESC, o.channel;
