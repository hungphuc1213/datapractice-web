-- Expected verdict: WA
-- Bug: breaks ties by customer_id descending
-- Bug (vi): tách đồng hạng theo customer_id giảm dần
WITH q AS (SELECT customer_id, spend_90d, NTILE(4) OVER (ORDER BY spend_90d DESC, customer_id DESC) AS quartile FROM customers)
SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
FROM q ORDER BY quartile, spend_90d DESC, customer_id;
