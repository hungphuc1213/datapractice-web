-- Expected verdict: WA
-- Bug: AVG over the joined rows averages lines, not orders
-- Bug (vi): AVG trên các dòng đã JOIN là trung bình dòng hàng, không phải đơn
SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, o.channel, COUNT(DISTINCT o.order_id) AS orders,
       ROUND(SUM(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS revenue, ROUND(AVG(oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0), 0) AS aov
FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed' GROUP BY 1, 2 ORDER BY 1, 2;
