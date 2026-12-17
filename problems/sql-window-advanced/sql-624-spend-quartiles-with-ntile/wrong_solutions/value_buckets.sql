-- Expected verdict: WA
-- Bug: splits the spend range into 4 equal-width buckets instead of 4 equal-size groups
-- Bug (vi): chia khoảng chi tiêu thành 4 đoạn bằng nhau thay vì 4 nhóm có số người bằng nhau
WITH q AS (SELECT customer_id, spend_90d,
                  5 - WIDTH_BUCKET(spend_90d, (SELECT MIN(spend_90d) FROM customers), (SELECT MAX(spend_90d) + 1 FROM customers), 4) AS quartile
           FROM customers)
SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
FROM q ORDER BY quartile, spend_90d DESC, customer_id;
