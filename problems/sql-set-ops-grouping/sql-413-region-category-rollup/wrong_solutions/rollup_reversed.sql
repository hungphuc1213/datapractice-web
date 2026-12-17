-- Expected verdict: WA
-- Bug: ROLLUP (category, region) gives subtotals per category instead of per region
-- Bug (vi): ROLLUP (category, region) cho tổng phụ theo danh mục thay vì theo vùng
SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
       CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category, SUM(amount) AS revenue
FROM sales WHERE NOT returned GROUP BY ROLLUP (category, region)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
