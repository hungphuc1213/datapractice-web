-- Expected verdict: WA
-- Bug: span_days forgets to count the first day (+1)
-- Bug (vi): span_days quên tính ngày đầu (+1)
SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
       MAX(ordered_at::date) - MIN(ordered_at::date) AS span_days, COUNT(DISTINCT ordered_at::date) AS active_days,
       ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
