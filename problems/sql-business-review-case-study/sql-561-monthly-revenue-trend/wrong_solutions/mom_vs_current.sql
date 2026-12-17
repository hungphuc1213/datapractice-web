-- Expected verdict: WA
-- Bug: divides the change by the current month
-- Bug (vi): chia mức thay đổi cho tháng hiện tại
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders WHERE status = 'delivered' GROUP BY 1)
SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / revenue, 1) AS mom_pct,
       SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
