-- Expected verdict: WA
-- Bug: distance_km < 8 for Medium -> exactly 8 km lands in Long
-- Bug (vi): Distance_km < 8 cho Medium → đúng 8 km rơi vào Long
SELECT CASE WHEN distance_km IS NULL THEN 'Unknown'
            WHEN distance_km < 3 THEN 'Short'
            WHEN distance_km < 8 THEN 'Medium'
            WHEN distance_km <= 15 THEN 'Long'
            ELSE 'Very Long' END AS distance_band,
       COUNT(*) AS trip_count, ROUND(AVG(fare)::numeric, 2) AS avg_fare,
       ROUND(AVG(duration_min)::numeric, 1) AS avg_duration_min
FROM trips
WHERE status = 'completed'
GROUP BY 1;
