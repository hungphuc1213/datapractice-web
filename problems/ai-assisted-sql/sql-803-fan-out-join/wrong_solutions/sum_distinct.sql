-- Expected verdict: WA
-- Bug: hides the fan-out with SUM(DISTINCT), which drops equal amounts
-- Bug (vi): che fan-out bằng SUM(DISTINCT) nên làm mất các số tiền trùng nhau
SELECT o.channel, COUNT(DISTINCT o.order_id) AS orders, SUM(DISTINCT i.quantity * i.unit_price) AS ordered_value, SUM(DISTINCT p.amount) AS paid_amount
FROM orders o LEFT JOIN order_items i ON i.order_id = o.order_id LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY o.channel ORDER BY ordered_value DESC, o.channel;
