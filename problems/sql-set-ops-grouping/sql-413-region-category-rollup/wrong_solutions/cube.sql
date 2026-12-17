-- Expected verdict: WA
-- Bug: CUBE adds per-category totals across regions too
-- Bug (vi): CUBE thêm cả tổng theo danh mục trên mọi vùng
SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
       CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category, SUM(amount) AS revenue
FROM sales WHERE NOT returned GROUP BY CUBE (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
