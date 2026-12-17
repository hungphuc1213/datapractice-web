-- Expected verdict: WA
-- Bug: EXCEPT ALL subtracts sale by sale and keeps duplicates
-- Bug (vi): EXCEPT ALL trừ từng giao dịch và giữ dòng trùng
SELECT customer_id FROM sales WHERE NOT returned AND sale_date < DATE '2026-01-01'
EXCEPT ALL SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' ORDER BY customer_id;
