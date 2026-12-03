-- Expected verdict: WA
-- Bug: no status filter -> cancelled / no-show requests are counted as trips
-- Bug (vi): Không lọc trạng thái → yêu cầu bị hủy / khách không xuất hiện bị tính là chuyến
SELECT driver_id, COUNT(*) AS car_trips, SUM(fare) AS total_fare, ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE service_tier IN ('Car', 'Car XL') AND driver_id IS NOT NULL
GROUP BY driver_id
HAVING COUNT(*) >= 3 AND AVG(fare) >= 12;
