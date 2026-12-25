-- Expected verdict: WA
-- Bug: joins the orders directly: a visitor with two orders is counted twice
-- Bug (vi): join thẳng bảng đơn: khách có hai đơn bị đếm hai lần
SELECT v.experiment, v.variant, COUNT(*) AS visitors, COUNT(o.order_id) AS buyers, ROUND(COUNT(o.order_id) * 100.0 / COUNT(*), 2) AS cvr_pct,
       ROUND(SUM(o.refunded) * 100.0 / NULLIF(COUNT(o.order_id), 0), 2) AS refund_rate_pct, ROUND(COALESCE(SUM(o.amount) FILTER (WHERE o.refunded = 0), 0) * 1.0 / COUNT(*), 0) AS kept_revenue_per_visitor
FROM visitors v LEFT JOIN orders o ON o.visitor_id = v.visitor_id GROUP BY v.experiment, v.variant ORDER BY v.experiment, v.variant;
