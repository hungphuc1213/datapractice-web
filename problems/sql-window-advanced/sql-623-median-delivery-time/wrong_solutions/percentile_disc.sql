-- Expected verdict: WA
-- Bug: PERCENTILE_DISC returns an existing value instead of interpolating
-- Bug (vi): PERCENTILE_DISC trả về một giá trị có sẵn thay vì nội suy
SELECT city, COUNT(*) AS deliveries, ROUND((PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS median_minutes,
       ROUND((PERCENTILE_DISC(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
FROM deliveries GROUP BY city ORDER BY city;
