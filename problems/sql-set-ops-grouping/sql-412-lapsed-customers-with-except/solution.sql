SELECT customer_id FROM sales WHERE NOT returned AND sale_date <  DATE '2026-01-01'
EXCEPT
SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
ORDER BY customer_id;
