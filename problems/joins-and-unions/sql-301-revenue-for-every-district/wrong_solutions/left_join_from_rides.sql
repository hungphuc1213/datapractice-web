-- Expected verdict: WA
-- Bug: rides LEFT JOIN stations LEFT JOIN districts -> empty districts are lost and unmappable rides form a NULL district row
-- Bug (vi): Rides LEFT JOIN stations LEFT JOIN districts → mất các quận trống và chuyến không gắn được quận tạo thành dòng quận NULL
SELECT z.district_id, z.district_name,
       COUNT(DISTINCT m.station_id) AS station_count,
       COUNT(t.ride_id) AS ride_count,
       COALESCE(SUM(t.fare), 0) AS total_revenue
FROM rides t
LEFT JOIN stations m ON t.station_id = m.station_id
LEFT JOIN districts z ON m.district_id = z.district_id
WHERE t.ride_status = 'completed'
GROUP BY z.district_id, z.district_name;
