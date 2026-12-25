-- Expected verdict: WA
-- Bug: claims cash for returned parcels
-- Bug (vi): đòi tiền cả đơn đã hoàn về
WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.paid, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.paid, 0)) AS outstanding,
       COUNT(*) FILTER (WHERE COALESCE(r.paid, 0) < d.cod_amount) AS open_orders
FROM deliveries d LEFT JOIN r ON r.order_id = d.order_id GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
