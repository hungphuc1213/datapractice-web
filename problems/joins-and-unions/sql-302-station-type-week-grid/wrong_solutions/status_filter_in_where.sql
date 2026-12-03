-- Expected verdict: WA
-- Bug: ride_status = 'completed' in WHERE after the LEFT JOIN -> empty cells (and station types without completed rides) disappear
-- Bug (vi): Ride_status = 'completed' ở WHERE sau LEFT JOIN → ô trống (và loại trạm không có chuyến hoàn thành) biến mất
SELECT c.station_type, w.week_start,
       COUNT(t.ride_id) AS ride_count,
       COALESCE(SUM(t.fare), 0) AS total_revenue
FROM (SELECT DISTINCT station_type FROM stations) c
CROSS JOIN report_weeks w
LEFT JOIN stations m ON m.station_type = c.station_type
LEFT JOIN rides t
    ON t.station_id = m.station_id
   AND DATE_TRUNC('week', t.ride_date)::date = w.week_start
WHERE t.ride_status = 'completed'
GROUP BY c.station_type, w.week_start
ORDER BY c.station_type, w.week_start;
