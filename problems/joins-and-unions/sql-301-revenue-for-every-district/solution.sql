SELECT
    d.district_id,
    d.district_name,
    COUNT(DISTINCT s.station_id)  AS station_count,
    COUNT(rd.ride_id)                AS ride_count,
    COALESCE(SUM(rd.fare), 0)     AS total_revenue
FROM rides rd
INNER JOIN stations s
    ON rd.station_id = s.station_id
   AND rd.ride_status = 'completed'        -- filter before the outer join, not in WHERE
RIGHT JOIN districts d        -- keeps every district, even without completed rides
    ON s.district_id = d.district_id
GROUP BY d.district_id, d.district_name;
