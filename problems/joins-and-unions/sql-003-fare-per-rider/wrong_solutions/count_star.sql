-- Expected verdict: WA
-- Bug: COUNT(*) instead of COUNT(t.ride_id) -> riders without rides are counted as 1
-- Bug (vi): COUNT(*) thay cho COUNT(t.ride_id) → khách không có chuyến bị tính là 1
SELECT u.rider_id, u.rider_name, u.home_district, COALESCE(SUM(t.fare), 0) AS total_fare, COUNT(*) AS completed_ride_count
FROM riders u
LEFT JOIN rides t ON u.rider_id = t.rider_id AND t.ride_status = 'completed'
GROUP BY u.rider_id, u.rider_name, u.home_district;
