WITH station_revenue AS (
    SELECT
        s.station_id,
        s.station_name,
        SUM(rd.fare) AS revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_id, s.station_name
)

SELECT
    station_id,
    station_name,
    revenue
FROM station_revenue
WHERE revenue > (SELECT AVG(revenue) FROM station_revenue);
