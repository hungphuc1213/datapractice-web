-- Expected verdict: WA
-- Bug: buyers counts customers of any order
-- Bug (vi): buyers đếm khách của mọi đơn
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, COUNT(*) AS orders, COUNT(*) FILTER (WHERE status = 'delivered') AS delivered,
                  SUM(amount) FILTER (WHERE status = 'delivered') AS revenue, COUNT(DISTINCT customer_id) AS buyers
           FROM orders GROUP BY 1),
     s AS (SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups FROM customers GROUP BY 1)
SELECT m.month_start, m.orders, m.delivered, m.revenue, ROUND(m.revenue::numeric / NULLIF(m.delivered, 0), 0) AS aov, m.buyers,
       COALESCE(s.new_signups, 0) AS new_signups,
       ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0 / LAG(m.revenue) OVER (ORDER BY m.month_start), 1) AS revenue_mom_pct
FROM m LEFT JOIN s ON s.month_start = m.month_start ORDER BY m.month_start;
