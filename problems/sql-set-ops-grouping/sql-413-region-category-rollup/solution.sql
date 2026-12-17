SELECT
    CASE WHEN GROUPING(region) = 1   THEN 'All regions'    ELSE region   END AS region,
    CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
    SUM(amount) AS revenue
FROM sales
WHERE NOT returned
GROUP BY ROLLUP (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
