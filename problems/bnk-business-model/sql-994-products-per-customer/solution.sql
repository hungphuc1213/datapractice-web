WITH p AS (SELECT customer_id, COUNT(DISTINCT product) AS n FROM accounts WHERE status = 'active' GROUP BY customer_id)
SELECT c.segment, COUNT(*) AS customers, ROUND(AVG(COALESCE(p.n, 0)), 2) AS products_per_customer,
       ROUND(COUNT(*) FILTER (WHERE COALESCE(p.n, 0) >= 2) * 100.0 / COUNT(*), 2) AS multi_product_pct
FROM customers c LEFT JOIN p ON p.customer_id = c.customer_id GROUP BY c.segment ORDER BY c.segment;
