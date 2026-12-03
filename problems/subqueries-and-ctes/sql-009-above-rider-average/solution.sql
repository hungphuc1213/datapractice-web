SELECT
    rd.ride_id,
    rd.rider_id,
    rd.fare,
    ROUND((
        SELECT AVG(rd2.fare)
        FROM rides rd2
        WHERE rd2.rider_id = rd.rider_id
          AND rd2.ride_status = 'completed'
    ), 2) AS rider_avg_fare
FROM rides rd
WHERE rd.ride_status = 'completed'
  AND rd.rider_id IS NOT NULL
  AND rd.fare > (
        SELECT AVG(rd3.fare)
        FROM rides rd3
        WHERE rd3.rider_id = rd.rider_id
          AND rd3.ride_status = 'completed'
  );
