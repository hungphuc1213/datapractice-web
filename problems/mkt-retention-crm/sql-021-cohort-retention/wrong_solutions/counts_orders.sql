-- Expected verdict: WA
-- Bug: counts orders: a customer with two orders looks like two returning customers
-- Bug (vi): đếm đơn: khách có hai đơn trông như hai khách quay lại
WITH f AS (SELECT customer_id, DATE_TRUNC('month', MIN(order_date)) AS m0 FROM orders GROUP BY customer_id),
a AS (
    SELECT f.m0, (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM f.m0)) * 12 + EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM f.m0) AS month_no,
           COUNT(*) AS customers
    FROM orders o JOIN f ON f.customer_id = o.customer_id GROUP BY 1, 2
)
SELECT TO_CHAR(m0, 'YYYY-MM') AS cohort, month_no::int AS month_no, customers, ROUND(customers * 100.0 / FIRST_VALUE(customers) OVER (PARTITION BY m0 ORDER BY month_no), 1) AS retention_pct
FROM a ORDER BY cohort, month_no;
