-- Expected verdict: WA
-- Bug: forgets to split by channel
-- Bug (vi): quên tách theo kênh
SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, 'all' AS channel, COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) / COUNT(DISTINCT o.order_id), 0) AS aov
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed' GROUP BY 1 ORDER BY 1;
