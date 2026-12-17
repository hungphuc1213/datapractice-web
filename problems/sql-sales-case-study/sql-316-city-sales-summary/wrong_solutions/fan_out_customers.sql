-- Expected verdict: WA
-- Bug: joins order lines first, so `customers` counts lines
-- Bug (vi): JOIN dòng hàng trước nên `customers` đếm dòng hàng
SELECT c.city, COUNT(*) AS customers, COUNT(DISTINCT o.customer_id) AS buyers,
       ROUND(COUNT(DISTINCT o.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
       ROUND(COALESCE(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0), 0) AS revenue
FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
LEFT JOIN order_items oi ON oi.order_id = o.order_id LEFT JOIN products p ON p.product_id = oi.product_id
GROUP BY c.city ORDER BY revenue DESC, c.city;
