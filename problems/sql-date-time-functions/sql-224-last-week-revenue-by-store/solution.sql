SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders
WHERE status = 'completed'
  AND ordered_at >= DATE '2026-03-15' - INTERVAL '7 days'
  AND ordered_at <  DATE '2026-03-15'
GROUP BY store
ORDER BY revenue DESC, store;
