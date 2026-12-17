-- Expected verdict: WA
-- Bug: starts the window on 2026-03-07
-- Bug (vi): bắt đầu khoảng từ 2026-03-07
SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
WHERE status = 'completed' AND ordered_at >= DATE '2026-03-15' - INTERVAL '8 days' AND ordered_at < DATE '2026-03-15'
GROUP BY store ORDER BY revenue DESC, store;
