-- Expected verdict: WA
-- Bug: counts distinct timestamps instead of distinct days
-- Bug (vi): đếm timestamp khác nhau thay vì ngày khác nhau
SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
       MAX(ordered_at::date) - MIN(ordered_at::date) + 1 AS span_days, COUNT(DISTINCT ordered_at) AS active_days,
       ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at), 2) AS orders_per_active_day
FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
