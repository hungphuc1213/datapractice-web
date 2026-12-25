-- Expected verdict: WA
-- Bug: loses the orders that were never paid, the real problem
-- Bug (vi): làm mất đơn chưa nộp đồng nào, đúng vấn đề cần tìm
WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(r.paid) AS cod_received, SUM(d.cod_amount - r.paid) AS outstanding, COUNT(*) FILTER (WHERE r.paid < d.cod_amount) AS open_orders
FROM deliveries d JOIN r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
