-- Expected verdict: WA
-- Bug: DENSE_RANK -> too many riders at rank 3 when there is a tie above
-- Bug (vi): DENSE_RANK → quá nhiều khách ở hạng 3 khi có bằng nhau ở phía trên
WITH rider_fares AS (
    SELECT rider_id, SUM(fare) AS total_fare FROM rides
    WHERE ride_status = 'completed' AND rider_id IS NOT NULL GROUP BY rider_id
),
ranked_riders AS (
    SELECT us.rider_id, u.rider_name, us.total_fare,
           DENSE_RANK() OVER (ORDER BY us.total_fare DESC) AS fare_rank
    FROM rider_fares us INNER JOIN riders u ON us.rider_id = u.rider_id
)
SELECT * FROM ranked_riders WHERE fare_rank <= 3;
