-- Expected verdict: WA
-- Bug: joins transfers row by row: an order paid in two parts owes its amount twice
-- Bug (vi): join từng lần chuyển: đơn trả hai lần bị tính nợ gấp đôi
SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.amount, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.amount, 0)) AS outstanding,
       COUNT(*) FILTER (WHERE COALESCE(r.amount, 0) < d.cod_amount) AS open_orders
FROM deliveries d LEFT JOIN remittances r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
