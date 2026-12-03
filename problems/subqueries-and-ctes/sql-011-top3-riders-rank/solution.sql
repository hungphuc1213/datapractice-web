WITH rider_fares AS (
    SELECT
        rider_id,
        SUM(fare) AS total_fare
    FROM rides
    WHERE ride_status = 'completed'
      AND rider_id IS NOT NULL
    GROUP BY rider_id
),

ranked_riders AS (
    SELECT
        rf.rider_id,
        p.rider_name,
        rf.total_fare,
        RANK() OVER (ORDER BY rf.total_fare DESC) AS fare_rank
    FROM rider_fares rf
    INNER JOIN riders p
        ON rf.rider_id = p.rider_id
)

SELECT
    rider_id,
    rider_name,
    total_fare,
    fare_rank
FROM ranked_riders
WHERE fare_rank <= 3;
