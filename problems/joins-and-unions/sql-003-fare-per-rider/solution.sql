SELECT
    p.rider_id,
    p.rider_name,
    p.home_district,
    COALESCE(SUM(rd.fare), 0) AS total_fare,
    COUNT(rd.ride_id)            AS completed_ride_count
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'
GROUP BY p.rider_id, p.rider_name, p.home_district;
