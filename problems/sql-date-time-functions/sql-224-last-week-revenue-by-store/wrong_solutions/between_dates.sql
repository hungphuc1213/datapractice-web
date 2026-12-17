-- Expected verdict: WA
-- Bug: `BETWEEN '2026-03-08' AND '2026-03-14'` stops at 2026-03-14 00:00:00 and drops that day's orders
-- Bug (vi): `BETWEEN '2026-03-08' AND '2026-03-14'` dừng ở 2026-03-14 00:00:00 nên mất đơn của ngày đó
SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
WHERE status = 'completed' AND ordered_at BETWEEN '2026-03-08' AND '2026-03-14'
GROUP BY store ORDER BY revenue DESC, store;
