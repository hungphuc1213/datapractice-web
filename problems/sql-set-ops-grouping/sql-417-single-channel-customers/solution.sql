(SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
 EXCEPT
 SELECT customer_id, 'online' FROM sales WHERE channel = 'store')
UNION ALL
(SELECT customer_id, 'store' FROM sales WHERE channel = 'store'
 EXCEPT
 SELECT customer_id, 'store' FROM sales WHERE channel = 'online')
ORDER BY customer_id;
