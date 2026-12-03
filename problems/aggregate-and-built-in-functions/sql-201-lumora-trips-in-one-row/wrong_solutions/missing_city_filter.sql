-- Expected verdict: WA
-- Bug: forgets WHERE city = 'Lumora' -> summarises every city
-- Bug (vi): Quên WHERE city = 'Lumora' → tổng hợp mọi thành phố
SELECT COUNT(*) AS total_trips, COUNT(fare) AS completed_trips, COUNT(rating) AS rated_trips,
       SUM(fare) AS total_fare, ROUND(AVG(fare)::numeric, 2) AS avg_fare,
       ROUND(AVG(rating)::numeric, 2) AS avg_rating, MAX(distance_km) AS max_distance_km,
       MIN(requested_at) AS first_request_at, MAX(requested_at) AS last_request_at
FROM trips;
