-- Expected verdict: WA
-- Bug: filters the right table in WHERE, which turns the LEFT JOIN into an INNER JOIN
-- Bug (vi): lọc bảng bên phải trong WHERE nên LEFT JOIN trở thành INNER JOIN
SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
FROM stores s
LEFT JOIN orders o ON o.store_id = s.store_id
WHERE o.status = 'completed'
GROUP BY s.store_id, s.store_name, s.region
ORDER BY revenue DESC, s.store_name;
