-- Expected verdict: WA
-- Bug: COUNT(*) after the LEFT JOIN -> an empty station_type-week cell gets ride_count = 1 instead of 0
-- Bug (vi): COUNT(*) sau LEFT JOIN → ô loại trạm-tuần trống có ride_count = 1 thay vì 0
SELECT c.station_type, w.week_start,
       COUNT(*) AS ride_count,
       COALESCE(SUM(wk.fare), 0) AS total_revenue
FROM (SELECT DISTINCT station_type FROM stations) c
CROSS JOIN report_weeks w
LEFT JOIN (
    SELECT m.station_type, t.ride_id, t.fare, DATE_TRUNC('week', t.ride_date)::date AS week_start
    FROM rides t
    JOIN stations m ON m.station_id = t.station_id
    WHERE t.ride_status = 'completed'
) wk ON wk.station_type = c.station_type AND wk.week_start = w.week_start
GROUP BY c.station_type, w.week_start
ORDER BY c.station_type, w.week_start;
