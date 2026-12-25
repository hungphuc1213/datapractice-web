-- Problem: sql-803-fan-out-join
-- Tables: orders, order_items, payments
-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.
-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.

SELECT o.channel, COUNT(DISTINCT o.order_id) AS orders,
       SUM(i.quantity * i.unit_price) AS ordered_value,
       SUM(p.amount) AS paid_amount
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.order_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY o.channel
ORDER BY ordered_value DESC, o.channel;
