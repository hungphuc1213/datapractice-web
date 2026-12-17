SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    COUNT(*)                              AS orders,
    SUM(amount)                           AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY DATE_TRUNC('month', ordered_at)::date
ORDER BY month_start;
