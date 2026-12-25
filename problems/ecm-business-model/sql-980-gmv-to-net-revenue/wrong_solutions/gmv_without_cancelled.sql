-- Expected verdict: WA
-- Bug: leaves cancelled orders out of GMV
-- Bug (vi): bỏ đơn hủy ra khỏi GMV
WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
SELECT o.channel, SUM(o.gross_amount) AS gmv, SUM(o.gross_amount - o.voucher - COALESCE(r.refunded, 0)) AS net_revenue,
       ROUND(SUM(o.gross_amount - o.voucher - COALESCE(r.refunded, 0)) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
FROM orders o LEFT JOIN r ON r.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.channel ORDER BY gmv DESC, o.channel;
