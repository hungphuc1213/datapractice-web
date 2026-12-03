-- Expected verdict: WA
-- Bug: no NULL branch -> GPS-lost trips land in ELSE 'Very Long'
-- Bug (vi): Không có nhánh NULL → chuyến mất GPS rơi vào ELSE 'Very Long'
SELECT CASE WHEN distance_km < 3 THEN 'Short'
            WHEN distance_km <= 8 THEN 'Medium'
            WHEN distance_km <= 15 THEN 'Long'
            ELSE 'Very Long' END AS distance_band,
       COUNT(*) AS trip_count, ROUND(AVG(fare)::numeric, 2) AS avg_fare,
       ROUND(AVG(duration_min)::numeric, 1) AS avg_duration_min
FROM trips
WHERE status = 'completed'
GROUP BY 1;
