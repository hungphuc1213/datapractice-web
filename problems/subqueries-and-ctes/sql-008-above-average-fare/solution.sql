SELECT
    ride_id,
    rider_id,
    fare
FROM rides
WHERE ride_status = 'completed'
  AND fare > (
        SELECT AVG(fare)
        FROM rides
        WHERE ride_status = 'completed'
  );
