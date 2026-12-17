-- Expected verdict: WA
-- Bug: uses the sign-up month instead of the first order month
-- Bug (vi): dùng tháng đăng ký thay vì tháng có đơn đầu tiên
WITH d AS (SELECT o.customer_id, o.amount, DATE_TRUNC('month', o.order_date)::date AS month_start, DATE_TRUNC('month', c.signup_date)::date AS first_month
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered')
SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
       COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
       COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0) AS new_revenue,
       COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0) AS returning_revenue
FROM d GROUP BY month_start ORDER BY month_start;
