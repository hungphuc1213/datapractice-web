-- Expected verdict: WA
-- Bug: joins refunds row by row, so an order with two refunds is counted twice
-- Bug (vi): join từng dòng refund nên đơn có hai lần hoàn bị cộng hai lần
SELECT o.channel, SUM(o.gross_amount) AS gmv,
       SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.amount, 0) ELSE 0 END) AS net_revenue,
       ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.amount, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
FROM orders o LEFT JOIN refunds r ON r.order_id = o.order_id GROUP BY o.channel ORDER BY gmv DESC, o.channel;
