SELECT
    s.station_type,
    SUM(rd.fare)   AS total_revenue,
    COUNT(rd.ride_id) AS ride_count
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
WHERE rd.ride_status = 'completed'
GROUP BY s.station_type;
