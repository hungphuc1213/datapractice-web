-- Expected verdict: WA
-- Bug: orders ascending, so the smallest spenders become Gold
-- Bug (vi): sắp tăng dần nên khách chi ít nhất thành Gold
WITH q AS (SELECT customer_id, spend_90d, NTILE(4) OVER (ORDER BY spend_90d, customer_id) AS quartile FROM customers)
SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
FROM q ORDER BY quartile, spend_90d DESC, customer_id;
