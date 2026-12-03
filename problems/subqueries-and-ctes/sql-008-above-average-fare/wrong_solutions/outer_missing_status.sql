-- Expected verdict: WA
-- Bug: Forgets the ride_status filter in the outer query -> cancelled rides leak in
-- Bug (vi): Quên lọc ride_status ở truy vấn ngoài → chuyến bị hủy lọt vào
SELECT ride_id, rider_id, fare
FROM rides
WHERE fare > (SELECT AVG(fare) FROM rides WHERE ride_status = 'completed');
