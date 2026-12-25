-- Problem: sql-804-missing-stores
-- Tables: stores, orders
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
FROM stores s
LEFT JOIN orders o ON o.store_id = s.store_id
WHERE o.status = 'completed'
GROUP BY s.store_id, s.store_name, s.region
ORDER BY revenue DESC, s.store_name;
