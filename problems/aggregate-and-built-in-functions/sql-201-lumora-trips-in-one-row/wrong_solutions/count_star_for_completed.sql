-- Expected verdict: WA
-- Bug: COUNT(*) used for completed_trips -> counts cancelled / no-show requests too
-- Bug (vi): Dùng COUNT(*) cho completed_trips → đếm cả yêu cầu bị hủy / khách không xuất hiện
SELECT COUNT(*) AS total_trips, COUNT(*) AS completed_trips, COUNT(rating) AS rated_trips,
       SUM(fare) AS total_fare, ROUND(AVG(fare)::numeric, 2) AS avg_fare,
       ROUND(AVG(rating)::numeric, 2) AS avg_rating, MAX(distance_km) AS max_distance_km,
       MIN(requested_at) AS first_request_at, MAX(requested_at) AS last_request_at
FROM trips
WHERE city = 'Lumora';
