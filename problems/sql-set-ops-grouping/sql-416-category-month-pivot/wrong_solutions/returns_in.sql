-- Expected verdict: WA
-- Bug: keeps returned sales
-- Bug (vi): giữ giao dịch bị trả
SELECT category, COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
       COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar, SUM(amount) AS q1_total
FROM sales WHERE sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
GROUP BY category ORDER BY category;
