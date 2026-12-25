SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
FROM stores s
LEFT JOIN orders o ON o.store_id = s.store_id AND o.status = 'completed'
GROUP BY s.store_id, s.store_name, s.region
ORDER BY revenue DESC, s.store_name;
