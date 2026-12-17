-- Expected verdict: WA
-- Bug: a single LIMIT 2 keeps two rows overall, not per quarter
-- Bug (vi): một LIMIT 2 chỉ giữ hai dòng cho cả kết quả, không phải mỗi quý
SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue, 1 AS city_rank FROM orders o
JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2 ORDER BY revenue DESC LIMIT 2;
