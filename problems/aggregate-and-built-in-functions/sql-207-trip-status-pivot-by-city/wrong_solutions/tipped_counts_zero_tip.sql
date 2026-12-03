-- Expected verdict: WA
-- Bug: COUNT(tip) as tipped trips -> a 0.00 tip is counted as a tip
-- Bug (vi): COUNT(tip) làm số chuyến có tip → tip 0.00 cũng bị tính là có tip
SELECT city, COUNT(*) AS total_requests,
       COUNT(*) FILTER (WHERE status = 'completed') AS completed_trips,
       COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled_trips,
       COUNT(*) FILTER (WHERE status = 'no_show') AS no_show_trips,
       ROUND(100.0 * COUNT(tip) / NULLIF(COUNT(*) FILTER (WHERE status = 'completed'), 0), 1) AS tipped_pct
FROM trips
GROUP BY city
ORDER BY city;
