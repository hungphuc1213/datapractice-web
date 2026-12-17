-- Expected verdict: WA
-- Bug: (100 - discount_pct) / 100 is an integer division (gives 0)
-- Bug (vi): (100 - discount_pct) / 100 là chia số nguyên (ra 0)
SELECT p.category, SUM(oi.quantity) AS units, ROUND(SUM(oi.quantity * p.unit_price * ((100 - oi.discount_pct) / 100)), 0) AS revenue
FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed' GROUP BY p.category ORDER BY revenue DESC, p.category;
