-- Expected verdict: WA
-- Bug: forgets the car-tier filter -> Bike trips are included
-- Bug (vi): Quên lọc hạng ô tô → tính cả chuyến Bike
SELECT driver_id, COUNT(*) AS car_trips, SUM(fare) AS total_fare, ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE status = 'completed'
GROUP BY driver_id
HAVING COUNT(*) >= 3 AND AVG(fare) >= 12;
