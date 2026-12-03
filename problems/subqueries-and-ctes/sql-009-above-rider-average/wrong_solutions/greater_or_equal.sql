-- Expected verdict: WA
-- Bug: Uses >= -> riders with a single ride (fare = average) slip in
-- Bug (vi): Dùng >= → khách chỉ có một chuyến (cước = trung bình) lọt vào
SELECT t.ride_id, t.rider_id, t.fare,
    ROUND((SELECT AVG(t2.fare) FROM rides t2 WHERE t2.rider_id = t.rider_id AND t2.ride_status = 'completed'), 2) AS rider_avg_fare
FROM rides t
WHERE t.ride_status = 'completed' AND t.rider_id IS NOT NULL
  AND t.fare >= (SELECT AVG(t3.fare) FROM rides t3 WHERE t3.rider_id = t.rider_id AND t3.ride_status = 'completed');
