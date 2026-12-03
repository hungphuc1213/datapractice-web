-- Expected verdict: WA
-- Bug: COALESCE(fare, 0) inside AVG -> non-completed requests drag the average down
-- Bug (vi): COALESCE(fare, 0) bên trong AVG → các yêu cầu không hoàn thành kéo trung bình xuống
SELECT COUNT(*) AS total_trips, COUNT(fare) AS completed_trips, COUNT(rating) AS rated_trips,
       SUM(fare) AS total_fare, ROUND(AVG(COALESCE(fare, 0))::numeric, 2) AS avg_fare,
       ROUND(AVG(rating)::numeric, 2) AS avg_rating, MAX(distance_km) AS max_distance_km,
       MIN(requested_at) AS first_request_at, MAX(requested_at) AS last_request_at
FROM trips
WHERE city = 'Lumora';
