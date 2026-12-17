-- Expected verdict: WA
-- Bug: the running total does not restart in January
-- Bug (vi): lũy kế không bắt đầu lại vào tháng 1
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders WHERE status = 'delivered' GROUP BY 1)
SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
       SUM(revenue) OVER (ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
