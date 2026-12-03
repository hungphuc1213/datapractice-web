-- Expected verdict: WA
-- Bug: The correlated subquery does not filter ride_status -> cancelled rides drag the average
-- Bug (vi): Subquery tương quan không lọc ride_status → chuyến bị hủy kéo lệch trung bình
SELECT t.ride_id, t.rider_id, t.fare,
    ROUND((SELECT AVG(t2.fare) FROM rides t2 WHERE t2.rider_id = t.rider_id), 2) AS rider_avg_fare
FROM rides t
WHERE t.ride_status = 'completed' AND t.rider_id IS NOT NULL
  AND t.fare > (SELECT AVG(t3.fare) FROM rides t3 WHERE t3.rider_id = t.rider_id);
