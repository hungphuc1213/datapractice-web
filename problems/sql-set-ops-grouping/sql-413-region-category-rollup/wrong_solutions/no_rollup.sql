-- Expected verdict: WA
-- Bug: plain GROUP BY: no subtotal and no total rows
-- Bug (vi): GROUP BY thường: không có dòng tổng phụ và tổng chung
SELECT region, category, SUM(amount) AS revenue FROM sales WHERE NOT returned
GROUP BY region, category ORDER BY region, category;
