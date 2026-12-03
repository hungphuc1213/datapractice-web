-- Expected verdict: WA
-- Bug: districts LEFT JOIN stations LEFT JOIN rides, then COUNT(DISTINCT m.station_id) -> also counts stations with no completed ride
-- Bug (vi): Districts LEFT JOIN stations LEFT JOIN rides, rồi COUNT(DISTINCT m.station_id) → đếm cả trạm không có chuyến hoàn thành
SELECT z.district_id, z.district_name,
       COUNT(DISTINCT m.station_id) AS station_count,
       COUNT(t.ride_id) AS ride_count,
       COALESCE(SUM(t.fare), 0) AS total_revenue
FROM districts z
LEFT JOIN stations m ON m.district_id = z.district_id
LEFT JOIN rides t ON t.station_id = m.station_id AND t.ride_status = 'completed'
GROUP BY z.district_id, z.district_name;
