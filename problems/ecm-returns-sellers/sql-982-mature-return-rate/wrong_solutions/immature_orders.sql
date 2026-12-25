-- Expected verdict: WA
-- Bug: includes June deliveries whose return window is still open
-- Bug (vi): tính cả đơn giao trong tháng 6 khi cửa sổ trả hàng chưa đóng
SELECT o.category, COUNT(DISTINCT o.order_id) AS delivered_orders, COUNT(DISTINCT r.order_id) AS returned_orders,
       ROUND(COUNT(DISTINCT r.order_id) * 100.0 / COUNT(DISTINCT o.order_id), 2) AS return_rate_pct
FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id AND r.return_date <= o.delivered_date + 30
WHERE o.delivered_date IS NOT NULL GROUP BY o.category ORDER BY return_rate_pct DESC, o.category;
