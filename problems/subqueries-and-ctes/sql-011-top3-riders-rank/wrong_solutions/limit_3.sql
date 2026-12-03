-- Expected verdict: WA
-- Bug: ORDER BY ... LIMIT 3 -> riders tied at rank 3 are cut off
-- Bug (vi): ORDER BY ... LIMIT 3 → khách đồng hạng 3 bị cắt mất
WITH rider_fares AS (
    SELECT rider_id, SUM(fare) AS total_fare FROM rides
    WHERE ride_status = 'completed' AND rider_id IS NOT NULL GROUP BY rider_id
)
SELECT us.rider_id, u.rider_name, us.total_fare,
       RANK() OVER (ORDER BY us.total_fare DESC) AS fare_rank
FROM rider_fares us INNER JOIN riders u ON us.rider_id = u.rider_id
ORDER BY us.total_fare DESC
LIMIT 3;
