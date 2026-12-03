-- Expected verdict: WA
-- Bug: AVG(fare) > 12 -> drops drivers averaging exactly 12.00
-- Bug (vi): AVG(fare) > 12 → loại mất tài xế có trung bình đúng 12.00
SELECT driver_id, COUNT(*) AS car_trips, SUM(fare) AS total_fare, ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE status = 'completed' AND service_tier IN ('Car', 'Car XL')
GROUP BY driver_id
HAVING COUNT(*) >= 3 AND AVG(fare) > 12;
