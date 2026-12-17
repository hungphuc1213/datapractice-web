SELECT
    c.customer_id,
    c.full_name,
    c.city,
    COUNT(o.order_id) AS cancelled_orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
WHERE NOT EXISTS (
    SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed'
)
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY c.customer_id;
