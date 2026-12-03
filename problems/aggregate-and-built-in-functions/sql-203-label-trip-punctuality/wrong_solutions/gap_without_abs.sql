-- Expected verdict: WA
-- Bug: gap without ABS -> negative values for early trips
-- Bug (vi): Chênh lệch không có ABS → giá trị âm với chuyến về sớm
SELECT trip_id, service_tier, status,
       CASE WHEN duration_min IS NULL THEN 'Not Completed'
            WHEN duration_min < eta_min THEN 'Early'
            WHEN duration_min > eta_min THEN 'Late'
            ELSE 'On Time' END AS punctuality,
       duration_min - eta_min AS eta_gap_min
FROM trips
WHERE city = 'Brightwater';
