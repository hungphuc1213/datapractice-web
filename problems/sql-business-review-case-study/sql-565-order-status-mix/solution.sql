SELECT
    CASE WHEN GROUPING(c.city) = 1 THEN 'All cities' ELSE c.city END                          AS city,
    COUNT(*)                                                                                  AS orders,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1)               AS delivered_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1)               AS cancelled_pct,
    ROUND(COUNT(*) FILTER (WHERE o.status = 'returned')  * 100.0 / COUNT(*), 1)               AS returned_pct,
    COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0)           AS lost_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY ROLLUP (c.city)
ORDER BY GROUPING(c.city), c.city;
