-- Expected verdict: WA
-- Bug: AOV effect multiplied by the previous orders (the effects no longer add up)
-- Bug (vi): hiệu ứng AOV nhân với số đơn tháng trước (hai hiệu ứng không còn cộng đúng)
WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue, SUM(amount)::numeric / COUNT(*) AS aov
           FROM orders WHERE status = 'completed' GROUP BY 1),
     w AS (SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue, LAG(aov) OVER (ORDER BY month) AS p_aov FROM m)
SELECT month, orders, revenue, revenue - p_revenue AS revenue_change, ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
       ROUND((aov - p_aov) * p_orders, 0) AS aov_effect
FROM w WHERE p_orders IS NOT NULL ORDER BY month;
