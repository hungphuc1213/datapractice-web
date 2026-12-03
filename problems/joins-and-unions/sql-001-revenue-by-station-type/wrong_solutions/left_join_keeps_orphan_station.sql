-- Expected verdict: WA
-- Bug: LEFT JOIN from rides -> an extra row with station_type = NULL for stations that do not exist
-- Bug (vi): LEFT JOIN từ rides → thêm một dòng station_type = NULL cho các trạm không tồn tại
SELECT m.station_type, SUM(t.fare) AS total_revenue, COUNT(t.ride_id) AS ride_count
FROM rides t
LEFT JOIN stations m ON t.station_id = m.station_id
WHERE t.ride_status = 'completed'
GROUP BY m.station_type;
