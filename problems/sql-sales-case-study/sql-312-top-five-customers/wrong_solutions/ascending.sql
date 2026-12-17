-- Expected verdict: WA
-- Bug: sorts ascending and returns the 5 smallest customers
-- Bug (vi): sắp xếp tăng dần nên trả về 5 khách nhỏ nhất
SELECT c.customer_id, c.full_name, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
GROUP BY c.customer_id, c.full_name ORDER BY revenue, c.customer_id LIMIT 5;
