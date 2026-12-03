SELECT
    driver_id,
    COUNT(*)                     AS car_trips,
    SUM(fare)                    AS total_fare,
    ROUND(AVG(fare)::numeric, 2) AS avg_fare
FROM trips
WHERE status = 'completed'
  AND service_tier IN ('Car', 'Car XL')
GROUP BY driver_id
HAVING COUNT(*) >= 3
   AND AVG(fare) >= 12;
