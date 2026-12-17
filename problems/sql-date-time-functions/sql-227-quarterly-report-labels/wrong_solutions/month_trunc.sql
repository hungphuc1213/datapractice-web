-- Expected verdict: WA
-- Bug: first_day truncates to the month, splitting each quarter into months
-- Bug (vi): first_day cắt theo tháng nên mỗi quý bị tách thành từng tháng
SELECT TO_CHAR(ordered_at, 'YYYY-"Q"Q') AS quarter_label, DATE_TRUNC('month', ordered_at)::date AS first_day,
       COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 2, 1;
