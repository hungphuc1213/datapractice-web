-- Expected verdict: WA
-- Bug: forgets status = 'completed' -> cancelled / no-show requests inflate the Unknown band
-- Bug (vi): Quên status = 'completed' → yêu cầu bị hủy / khách không xuất hiện làm phình nhóm Unknown
SELECT CASE WHEN distance_km IS NULL THEN 'Unknown'
            WHEN distance_km < 3 THEN 'Short'
            WHEN distance_km <= 8 THEN 'Medium'
            WHEN distance_km <= 15 THEN 'Long'
            ELSE 'Very Long' END AS distance_band,
       COUNT(*) AS trip_count, ROUND(AVG(fare)::numeric, 2) AS avg_fare,
       ROUND(AVG(duration_min)::numeric, 1) AS avg_duration_min
FROM trips
GROUP BY 1;
