SELECT
    store,
    COUNT(*) AS deliveries,
    ROUND(AVG(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS avg_minutes,
    ROUND(MAX(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS max_minutes
FROM orders
WHERE channel = 'delivery' AND delivered_at IS NOT NULL
GROUP BY store
ORDER BY store;
