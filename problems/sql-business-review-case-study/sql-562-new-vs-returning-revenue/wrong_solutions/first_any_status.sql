-- Expected verdict: WA
-- Bug: the first month counts cancelled orders too
-- Bug (vi): tháng đầu tiên tính cả đơn bị hủy
WITH f AS (SELECT customer_id, MIN(DATE_TRUNC('month', order_date)::date) AS first_month FROM orders GROUP BY customer_id),
     d AS (SELECT o.customer_id, o.amount, DATE_TRUNC('month', o.order_date)::date AS month_start, f.first_month FROM orders o JOIN f ON f.customer_id = o.customer_id WHERE o.status = 'delivered')
SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
       COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
       COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0) AS new_revenue,
       COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0) AS returning_revenue
FROM d GROUP BY month_start ORDER BY month_start;
