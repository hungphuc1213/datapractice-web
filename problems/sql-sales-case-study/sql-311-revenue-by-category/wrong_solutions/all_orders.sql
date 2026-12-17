-- Expected verdict: WA
-- Bug: keeps lines of cancelled orders
-- Bug (vi): giữ dòng hàng của đơn bị hủy
SELECT p.category, SUM(oi.quantity) AS units, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue
FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category ORDER BY revenue DESC, p.category;
