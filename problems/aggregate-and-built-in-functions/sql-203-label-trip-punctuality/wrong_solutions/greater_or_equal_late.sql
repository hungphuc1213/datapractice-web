-- Expected verdict: WA
-- Bug: >= for Late -> on-time trips are labelled Late
-- Bug (vi): >= cho Late → chuyến đúng giờ bị gắn nhãn Late
SELECT trip_id, service_tier, status,
       CASE WHEN duration_min IS NULL THEN 'Not Completed'
            WHEN duration_min >= eta_min THEN 'Late'
            WHEN duration_min < eta_min THEN 'Early'
            ELSE 'On Time' END AS punctuality,
       ABS(duration_min - eta_min) AS eta_gap_min
FROM trips
WHERE city = 'Brightwater';
