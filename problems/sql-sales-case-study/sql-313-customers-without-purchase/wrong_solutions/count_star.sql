-- Expected verdict: WA
-- Bug: COUNT(*) gives 1 for customers without any order
-- Bug (vi): COUNT(*) ra 1 cho khách không có đơn nào
SELECT c.customer_id, c.full_name, c.city, COUNT(*) AS cancelled_orders FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
WHERE NOT EXISTS (SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed')
GROUP BY c.customer_id, c.full_name, c.city ORDER BY c.customer_id;
