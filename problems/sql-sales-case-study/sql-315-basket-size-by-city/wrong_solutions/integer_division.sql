-- Expected verdict: WA
-- Bug: integer division drops the decimals
-- Bug (vi): chia số nguyên làm mất phần thập phân
SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity) / COUNT(DISTINCT o.order_id), 2) AS avg_units,
       ROUND(COUNT(*) / COUNT(DISTINCT o.order_id), 2) AS avg_lines
FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.status = 'completed' GROUP BY c.city ORDER BY c.city;
