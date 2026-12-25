-- Expected verdict: WA
-- Bug: keeps the revenue of refunded orders
-- Bug (vi): vẫn tính doanh thu của đơn đã hoàn tiền
WITH b AS (SELECT visitor_id, SUM(amount) AS kept, COUNT(*) AS orders, SUM(refunded) AS refunds FROM orders GROUP BY visitor_id)
SELECT v.experiment, v.variant, COUNT(*) AS visitors, COUNT(b.visitor_id) AS buyers, ROUND(COUNT(b.visitor_id) * 100.0 / COUNT(*), 2) AS cvr_pct,
       ROUND(SUM(b.refunds) * 100.0 / NULLIF(SUM(b.orders), 0), 2) AS refund_rate_pct, ROUND(COALESCE(SUM(b.kept), 0) * 1.0 / COUNT(*), 0) AS kept_revenue_per_visitor
FROM visitors v LEFT JOIN b ON b.visitor_id = v.visitor_id GROUP BY v.experiment, v.variant ORDER BY v.experiment, v.variant;
