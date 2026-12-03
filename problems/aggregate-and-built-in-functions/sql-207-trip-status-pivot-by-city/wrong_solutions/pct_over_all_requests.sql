-- Expected verdict: WA
-- Bug: divides by all requests instead of completed trips
-- Bug (vi): Chia cho mọi yêu cầu thay vì số chuyến hoàn thành
SELECT city, COUNT(*) AS total_requests,
       COUNT(*) FILTER (WHERE status = 'completed') AS completed_trips,
       COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled_trips,
       COUNT(*) FILTER (WHERE status = 'no_show') AS no_show_trips,
       ROUND(100.0 * COUNT(*) FILTER (WHERE tip > 0) / NULLIF(COUNT(*), 0), 1) AS tipped_pct
FROM trips
GROUP BY city
ORDER BY city;
