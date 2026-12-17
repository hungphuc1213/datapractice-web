-- Expected verdict: WA
-- Bug: lists everyone who has a cancelled order, even if they also completed one
-- Bug (vi): liệt kê mọi khách có đơn hủy, kể cả khi họ cũng có đơn hoàn thành
SELECT c.customer_id, c.full_name, c.city, COUNT(o.order_id) AS cancelled_orders FROM customers c
JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
GROUP BY c.customer_id, c.full_name, c.city ORDER BY c.customer_id;
