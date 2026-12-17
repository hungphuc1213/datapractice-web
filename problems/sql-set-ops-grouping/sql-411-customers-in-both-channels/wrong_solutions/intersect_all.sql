-- Expected verdict: WA
-- Bug: INTERSECT ALL keeps a customer several times
-- Bug (vi): INTERSECT ALL giữ một khách nhiều lần
SELECT customer_id FROM sales WHERE channel = 'online' INTERSECT ALL SELECT customer_id FROM sales WHERE channel = 'store' ORDER BY customer_id;
