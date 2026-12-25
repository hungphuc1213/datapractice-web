WITH i AS (
    SELECT order_id, SUM(quantity * unit_price) AS ordered_value
    FROM order_items
    GROUP BY order_id
),
p AS (
    SELECT order_id, SUM(amount) AS paid_amount
    FROM payments
    GROUP BY order_id
)
SELECT o.channel, COUNT(*) AS orders, SUM(i.ordered_value) AS ordered_value, SUM(p.paid_amount) AS paid_amount
FROM orders o
LEFT JOIN i ON i.order_id = o.order_id
LEFT JOIN p ON p.order_id = o.order_id
GROUP BY o.channel
ORDER BY ordered_value DESC, o.channel;
