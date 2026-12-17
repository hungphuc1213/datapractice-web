-- Expected verdict: WA
-- Bug: counts cancelled and returned orders as revenue
-- Bug (vi): tính cả đơn hủy và đơn trả vào doanh thu
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders GROUP BY 1)
SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
       SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
