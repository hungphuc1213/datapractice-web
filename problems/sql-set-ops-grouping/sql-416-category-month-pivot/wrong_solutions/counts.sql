-- Expected verdict: WA
-- Bug: counts sales instead of summing the amount
-- Bug (vi): đếm số giao dịch thay vì cộng amount
SELECT category, COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1) AS jan,
       COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2) AS feb,
       COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3) AS mar, COUNT(*) AS q1_total
FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
GROUP BY category ORDER BY category;
