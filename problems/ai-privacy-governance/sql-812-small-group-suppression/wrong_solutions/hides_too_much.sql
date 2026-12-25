-- Expected verdict: WA
-- Bug: uses > instead of >=, hiding a group of exactly the minimum size, and removes small cities
-- Bug (vi): loại hẳn các thành phố nhỏ khỏi bảng
SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers, ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) AS avg_spend, false AS is_suppressed
FROM purchases p CROSS JOIN privacy_rules r GROUP BY p.city, r.min_customers HAVING COUNT(DISTINCT p.customer_id) > r.min_customers ORDER BY p.city;
