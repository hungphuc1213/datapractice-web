-- Expected verdict: WA
-- Bug: INNER JOIN -> riders without rides disappear
-- Bug (vi): INNER JOIN → khách không có chuyến biến mất
SELECT u.rider_id, u.rider_name, u.home_district, SUM(t.fare) AS total_fare, COUNT(t.ride_id) AS completed_ride_count
FROM riders u
INNER JOIN rides t ON u.rider_id = t.rider_id
WHERE t.ride_status = 'completed'
GROUP BY u.rider_id, u.rider_name, u.home_district;
