-- Expected verdict: WA
-- Bug: joins customers per sign-up month into the orders, multiplying the order counts
-- Bug (vi): JOIN khách theo tháng đăng ký vào bảng đơn, nhân số đơn lên
SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, COUNT(*) AS orders, COUNT(*) FILTER (WHERE o.status = 'delivered') AS delivered,
       SUM(o.amount) FILTER (WHERE o.status = 'delivered') AS revenue,
       ROUND(SUM(o.amount) FILTER (WHERE o.status = 'delivered')::numeric / NULLIF(COUNT(*) FILTER (WHERE o.status = 'delivered'), 0), 0) AS aov,
       COUNT(DISTINCT o.customer_id) FILTER (WHERE o.status = 'delivered') AS buyers, COUNT(c.customer_id) AS new_signups,
       NULL::numeric AS revenue_mom_pct
FROM orders o LEFT JOIN customers c ON DATE_TRUNC('month', c.signup_date) = DATE_TRUNC('month', o.order_date)
GROUP BY 1 ORDER BY 1;
