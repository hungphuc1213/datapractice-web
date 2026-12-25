-- Expected verdict: WA
-- Bug: applies the rule to the number of purchases, not customers
-- Bug (vi): áp quy định lên số lần mua thay vì số khách
SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
       CASE WHEN COUNT(*) >= r.min_customers
            THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
       COUNT(*) < r.min_customers AS is_suppressed
FROM purchases p
CROSS JOIN privacy_rules r
GROUP BY p.city, r.min_customers
ORDER BY p.city;
