-- Expected verdict: WA
-- Bug: counts returned sales as buying
-- Bug (vi): tính cả giao dịch bị trả là có mua
SELECT customer_id FROM sales WHERE sale_date < DATE '2026-01-01'
EXCEPT SELECT customer_id FROM sales WHERE sale_date >= DATE '2026-01-01' ORDER BY customer_id;
