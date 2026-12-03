-- Expected verdict: WA
-- Bug: ROW_NUMBER -> tied riders are cut off
-- Bug (vi): ROW_NUMBER → khách đồng hạng bị cắt mất
WITH rider_fares AS (
    SELECT rider_id, SUM(fare) AS total_fare FROM rides
    WHERE ride_status = 'completed' AND rider_id IS NOT NULL GROUP BY rider_id
),
ranked_riders AS (
    SELECT us.rider_id, u.rider_name, us.total_fare,
           ROW_NUMBER() OVER (ORDER BY us.total_fare DESC, us.rider_id) AS fare_rank
    FROM rider_fares us INNER JOIN riders u ON us.rider_id = u.rider_id
)
SELECT * FROM ranked_riders WHERE fare_rank <= 3;
