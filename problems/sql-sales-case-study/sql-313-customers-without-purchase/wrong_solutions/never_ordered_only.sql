-- Expected verdict: WA
-- Bug: keeps only customers with no order at all (forgets the cancelled-only ones)
-- Bug (vi): chỉ giữ khách chưa từng đặt đơn (bỏ sót khách chỉ có đơn hủy)
SELECT c.customer_id, c.full_name, c.city, 0 AS cancelled_orders FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL ORDER BY c.customer_id;
