-- Expected verdict: WA
-- Bug: leaves NULL for a month without sales
-- Bug (vi): để NULL cho tháng không có doanh số
SELECT category, SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1) AS jan,
       SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2) AS feb,
       SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3) AS mar, SUM(amount) AS q1_total
FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
GROUP BY category ORDER BY category;
