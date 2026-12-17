-- Expected verdict: WA
-- Bug: COUNT(o.order_id) counts lines after the join
-- Bug (vi): COUNT(o.order_id) đếm dòng hàng sau khi JOIN
SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, o.channel, COUNT(o.order_id) AS orders,
       ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue, ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0) / COUNT(o.order_id), 0) AS aov
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed' GROUP BY 1, 2 ORDER BY 1, 2;
