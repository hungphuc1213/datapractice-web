-- Expected verdict: WA
-- Bug: a second order on the first day counts as a repeat
-- Bug (vi): đơn thứ hai trong ngày đầu tiên được tính là mua lại
WITH d AS (SELECT customer_id, order_id, order_date, MIN(order_date) OVER (PARTITION BY customer_id) AS first_date,
                  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn FROM orders WHERE status = 'delivered'),
     per_customer AS (SELECT customer_id, BOOL_OR(rn > 1 AND order_date - first_date <= 30) AS repeated FROM d GROUP BY customer_id)
SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
       ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
