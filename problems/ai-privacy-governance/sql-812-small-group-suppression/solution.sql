SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
       CASE WHEN COUNT(DISTINCT p.customer_id) >= r.min_customers
            THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
       COUNT(DISTINCT p.customer_id) < r.min_customers AS is_suppressed
FROM purchases p
CROSS JOIN privacy_rules r
GROUP BY p.city, r.min_customers
ORDER BY p.city;
