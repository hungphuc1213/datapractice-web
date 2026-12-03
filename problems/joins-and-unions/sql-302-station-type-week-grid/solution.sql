WITH station_types AS (
    -- one row per station_type, even if several stations share it
    SELECT DISTINCT station_type
    FROM stations
),
weekly AS (
    -- completed rides per (station_type, Monday-based week)
    SELECT
        s.station_type,
        DATE_TRUNC('week', rd.ride_date)::date AS week_start,
        COUNT(rd.ride_id)                      AS ride_count,
        SUM(rd.fare)                        AS total_revenue
    FROM rides rd
    INNER JOIN stations s
        ON rd.station_id = s.station_id
    WHERE rd.ride_status = 'completed'
    GROUP BY s.station_type, DATE_TRUNC('week', rd.ride_date)::date
)
SELECT
    c.station_type,
    w.week_start,
    COALESCE(wk.ride_count, 0)     AS ride_count,
    COALESCE(wk.total_revenue, 0) AS total_revenue
FROM station_types c
CROSS JOIN report_weeks w          -- every station_type x every report week
LEFT JOIN weekly wk
    ON wk.station_type = c.station_type
   AND wk.week_start = w.week_start
ORDER BY c.station_type, w.week_start;
