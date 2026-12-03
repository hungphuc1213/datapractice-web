-- Expected verdict: WA
-- Bug: COUNT(*) used for trips_completed -> counts every request
-- Bug (vi): Dùng COUNT(*) cho trips_completed → đếm mọi yêu cầu
SELECT city, service_tier, COUNT(*) AS trips_requested, COUNT(*) AS trips_completed,
       COALESCE(SUM(fare), 0) AS total_fare, COALESCE(SUM(tip), 0) AS total_tips
FROM trips
GROUP BY city, service_tier;
