-- Expected verdict: WA
-- Bug: counts return parcels, so an order in two parcels counts twice
-- Bug (vi): đếm kiện trả nên đơn trả làm hai kiện bị tính hai lần
SELECT o.category, COUNT(DISTINCT o.order_id) AS delivered_orders, COUNT(r.return_id) AS returned_orders,
       ROUND(COUNT(r.return_id) * 100.0 / COUNT(DISTINCT o.order_id), 2) AS return_rate_pct
FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id AND r.return_date <= o.delivered_date + 30
WHERE o.delivered_date <= DATE '2026-05-31' GROUP BY o.category ORDER BY return_rate_pct DESC, o.category;
