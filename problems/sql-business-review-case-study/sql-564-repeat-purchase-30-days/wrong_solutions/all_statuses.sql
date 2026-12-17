-- Expected verdict: WA
-- Bug: a cancelled order counts as the repeat
-- Bug (vi): đơn bị hủy cũng được tính là lần mua lại
WITH d AS (SELECT customer_id, order_date, status, MIN(order_date) FILTER (WHERE status = 'delivered') OVER (PARTITION BY customer_id) AS first_date FROM orders),
     per_customer AS (SELECT customer_id, BOOL_OR(order_date - first_date BETWEEN 1 AND 30) AS repeated FROM d WHERE first_date IS NOT NULL GROUP BY customer_id)
SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
       ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
