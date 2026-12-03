-- Expected verdict: WA
-- Bug: ride_date BETWEEN week_start AND week_start + 7 -> a ride on the next Monday is counted in two weeks
-- Bug (vi): Ride_date BETWEEN week_start AND week_start + 7 → chuyến vào Thứ Hai kế tiếp bị tính vào hai tuần
SELECT c.station_type, w.week_start,
       COUNT(t.ride_id) AS ride_count,
       COALESCE(SUM(t.fare), 0) AS total_revenue
FROM (SELECT DISTINCT station_type FROM stations) c
CROSS JOIN report_weeks w
LEFT JOIN stations m ON m.station_type = c.station_type
LEFT JOIN rides t
    ON t.station_id = m.station_id
   AND t.ride_status = 'completed'
   AND t.ride_date BETWEEN w.week_start AND w.week_start + 7
GROUP BY c.station_type, w.week_start
ORDER BY c.station_type, w.week_start;
