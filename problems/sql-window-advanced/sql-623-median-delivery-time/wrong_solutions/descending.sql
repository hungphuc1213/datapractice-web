-- Expected verdict: WA
-- Bug: orders minutes descending, so 0.9 becomes the 10th percentile
-- Bug (vi): sắp minutes giảm dần nên 0.9 thành phân vị 10
SELECT city, COUNT(*) AS deliveries, ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes DESC))::numeric, 1) AS median_minutes,
       ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes DESC))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
FROM deliveries GROUP BY city ORDER BY city;
