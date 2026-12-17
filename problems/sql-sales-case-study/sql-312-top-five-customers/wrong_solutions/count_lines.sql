-- Expected verdict: WA
-- Bug: COUNT(*) counts order lines, not orders
-- Bug (vi): COUNT(*) đếm dòng hàng chứ không phải đơn
SELECT c.customer_id, c.full_name, COUNT(*) AS orders, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
GROUP BY c.customer_id, c.full_name ORDER BY revenue DESC, c.customer_id LIMIT 5;
