-- Expected verdict: WA
-- Bug: integer division truncates orders_per_active_day
-- Bug (vi): chia số nguyên làm mất phần thập phân của orders_per_active_day
SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
       MAX(ordered_at::date) - MIN(ordered_at::date) + 1 AS span_days, COUNT(DISTINCT ordered_at::date) AS active_days,
       ROUND(COUNT(*) / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
