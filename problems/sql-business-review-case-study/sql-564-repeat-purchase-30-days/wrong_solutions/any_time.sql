-- Expected verdict: WA
-- Bug: counts any later order, not only within 30 days
-- Bug (vi): tính mọi đơn sau đó, không chỉ trong 30 ngày
WITH d AS (SELECT customer_id, order_date, MIN(order_date) OVER (PARTITION BY customer_id) AS first_date FROM orders WHERE status = 'delivered'),
     per_customer AS (SELECT customer_id, BOOL_OR(order_date - first_date >= 1) AS repeated FROM d GROUP BY customer_id)
SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
       ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
