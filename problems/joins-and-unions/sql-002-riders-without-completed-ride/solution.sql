SELECT
    p.rider_id,
    p.rider_name
FROM riders p
LEFT JOIN rides rd
    ON p.rider_id = rd.rider_id
   AND rd.ride_status = 'completed'   -- filter in ON, not WHERE, to keep riders without completed ride
WHERE rd.ride_id IS NULL;
