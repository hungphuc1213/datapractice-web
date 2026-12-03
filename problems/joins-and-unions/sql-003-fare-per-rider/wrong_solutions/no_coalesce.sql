-- Expected verdict: WA
-- Bug: No COALESCE -> total_fare is NULL instead of 0
-- Bug (vi): Không có COALESCE → total_fare là NULL thay vì 0
SELECT u.rider_id, u.rider_name, u.home_district, SUM(t.fare) AS total_fare, COUNT(t.ride_id) AS completed_ride_count
FROM riders u
LEFT JOIN rides t ON u.rider_id = t.rider_id AND t.ride_status = 'completed'
GROUP BY u.rider_id, u.rider_name, u.home_district;
