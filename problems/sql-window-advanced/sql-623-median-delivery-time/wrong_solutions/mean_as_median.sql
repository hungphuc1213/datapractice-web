-- Expected verdict: WA
-- Bug: uses the mean as the median
-- Bug (vi): dùng trung bình làm trung vị
SELECT city, COUNT(*) AS deliveries, ROUND(AVG(minutes), 1) AS median_minutes,
       ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
FROM deliveries GROUP BY city ORDER BY city;
