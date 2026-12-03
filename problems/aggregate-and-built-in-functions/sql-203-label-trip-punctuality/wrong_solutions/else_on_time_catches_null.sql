-- Expected verdict: WA
-- Bug: no NULL branch -> non-completed trips fall into ELSE 'On Time'
-- Bug (vi): Không có nhánh NULL → chuyến không hoàn thành rơi vào ELSE 'On Time'
SELECT trip_id, service_tier, status,
       CASE WHEN duration_min < eta_min THEN 'Early'
            WHEN duration_min > eta_min THEN 'Late'
            ELSE 'On Time' END AS punctuality,
       ABS(duration_min - eta_min) AS eta_gap_min
FROM trips
WHERE city = 'Brightwater';
