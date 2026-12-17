-- Expected verdict: WA
-- Bug: returns every online customer
-- Bug (vi): trả về mọi khách online
SELECT DISTINCT customer_id FROM sales WHERE channel = 'online' ORDER BY customer_id;
