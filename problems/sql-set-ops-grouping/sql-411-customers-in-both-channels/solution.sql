SELECT customer_id FROM sales WHERE channel = 'online'
INTERSECT
SELECT customer_id FROM sales WHERE channel = 'store'
ORDER BY customer_id;
