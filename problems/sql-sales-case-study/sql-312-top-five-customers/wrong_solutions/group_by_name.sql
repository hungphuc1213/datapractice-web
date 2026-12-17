-- Expected verdict: WA
-- Bug: groups by name, merging two customers called the same
-- Bug (vi): GROUP BY theo tên nên gộp hai khách trùng tên
SELECT MIN(c.customer_id) AS customer_id, c.full_name, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
GROUP BY c.full_name ORDER BY revenue DESC, customer_id LIMIT 5;
