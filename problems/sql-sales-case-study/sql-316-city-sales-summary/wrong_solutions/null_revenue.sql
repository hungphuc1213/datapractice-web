-- Expected verdict: WA
-- Bug: leaves revenue NULL for the city without buyers
-- Bug (vi): để revenue là NULL với thành phố không có người mua
WITH sales AS (SELECT o.customer_id, SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) AS revenue FROM orders o
               JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
               WHERE o.status = 'completed' GROUP BY o.customer_id)
SELECT c.city, COUNT(*) AS customers, COUNT(s.customer_id) AS buyers, ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
       ROUND(SUM(s.revenue), 0) AS revenue
FROM customers c LEFT JOIN sales s ON s.customer_id = c.customer_id GROUP BY c.city ORDER BY revenue DESC NULLS LAST, c.city;
