-- Expected verdict: WA
-- Bug: keeps cancelled orders
-- Bug (vi): giữ cả đơn bị hủy
SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_units,
       ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_lines
FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.city ORDER BY c.city;
