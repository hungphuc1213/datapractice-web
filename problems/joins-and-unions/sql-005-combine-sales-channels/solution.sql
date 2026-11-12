SELECT store_id, order_date, amount, 'online' AS channel
FROM orders_online

UNION ALL

SELECT store_id, order_date, amount, 'offline' AS channel
FROM orders_offline;
