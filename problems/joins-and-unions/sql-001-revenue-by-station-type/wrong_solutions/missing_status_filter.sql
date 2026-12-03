-- Expected verdict: WA
-- Bug: Forgets to filter ride_status = 'completed'
-- Bug (vi): Quên lọc ride_status = 'completed'
SELECT m.station_type, SUM(t.fare) AS total_revenue, COUNT(t.ride_id) AS ride_count
FROM rides t
INNER JOIN stations m ON t.station_id = m.station_id
GROUP BY m.station_type;
