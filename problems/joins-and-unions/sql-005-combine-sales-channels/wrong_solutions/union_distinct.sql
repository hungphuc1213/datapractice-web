-- Expected verdict: WA
-- Bug: UNION (DISTINCT) -> identical orders inside the same table are lost
SELECT store_id, order_date, amount, 'online' AS channel FROM orders_online
UNION
SELECT store_id, order_date, amount, 'offline' AS channel FROM orders_offline;
