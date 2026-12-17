-- Expected verdict: WA
-- Bug: `<= '2026-03-15'` also keeps the order at exactly midnight of the report day
-- Bug (vi): `<= '2026-03-15'` giữ cả đơn đúng 0 giờ ngày chạy báo cáo
SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
WHERE status = 'completed' AND ordered_at >= '2026-03-08' AND ordered_at <= '2026-03-15'
GROUP BY store ORDER BY revenue DESC, store;
