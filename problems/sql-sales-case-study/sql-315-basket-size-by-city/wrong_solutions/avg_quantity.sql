-- Expected verdict: WA
-- Bug: AVG(quantity) is units per line, not per order
-- Bug (vi): AVG(quantity) là số đơn vị mỗi dòng, không phải mỗi đơn
SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(AVG(oi.quantity), 2) AS avg_units,
       ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_lines
FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'completed' GROUP BY c.city ORDER BY c.city;
