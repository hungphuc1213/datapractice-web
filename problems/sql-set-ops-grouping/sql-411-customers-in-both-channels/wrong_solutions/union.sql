-- Expected verdict: WA
-- Bug: UNION returns customers of either channel
-- Bug (vi): UNION trả về khách của một trong hai kênh
SELECT customer_id FROM sales WHERE channel = 'online' UNION SELECT customer_id FROM sales WHERE channel = 'store' ORDER BY customer_id;
