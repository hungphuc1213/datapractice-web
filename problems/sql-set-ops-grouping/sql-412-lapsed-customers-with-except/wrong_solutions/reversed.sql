-- Expected verdict: WA
-- Bug: subtracts in the wrong direction (new customers of 2026)
-- Bug (vi): trừ ngược chiều (ra khách mới của 2026)
SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
EXCEPT SELECT customer_id FROM sales WHERE NOT returned AND sale_date < DATE '2026-01-01' ORDER BY customer_id;
