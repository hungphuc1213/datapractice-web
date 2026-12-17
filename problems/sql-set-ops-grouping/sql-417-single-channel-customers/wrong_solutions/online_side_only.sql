-- Expected verdict: WA
-- Bug: returns only the online-only customers
-- Bug (vi): chỉ trả về khách chỉ mua online
SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
EXCEPT SELECT customer_id, 'online' FROM sales WHERE channel = 'store' ORDER BY customer_id;
