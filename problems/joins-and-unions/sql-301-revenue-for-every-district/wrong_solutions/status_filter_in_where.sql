-- Expected verdict: WA
-- Bug: Puts ride_status = 'completed' in WHERE after the RIGHT JOIN -> districts without completed rides disappear
-- Bug (vi): Đặt ride_status = 'completed' ở WHERE sau RIGHT JOIN → quận không có chuyến hoàn thành biến mất
SELECT z.district_id, z.district_name,
       COUNT(DISTINCT m.station_id) AS station_count,
       COUNT(t.ride_id) AS ride_count,
       COALESCE(SUM(t.fare), 0) AS total_revenue
FROM rides t
INNER JOIN stations m ON t.station_id = m.station_id
RIGHT JOIN districts z ON m.district_id = z.district_id
WHERE t.ride_status = 'completed'
GROUP BY z.district_id, z.district_name;
