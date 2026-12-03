-- Expected verdict: WA
-- Bug: filters completed trips in WHERE -> wrong trips_requested and groups without completed trips vanish
-- Bug (vi): Lọc chuyến hoàn thành ở WHERE → sai trips_requested và các nhóm không có chuyến hoàn thành biến mất
SELECT city, service_tier, COUNT(*) AS trips_requested, COUNT(*) AS trips_completed,
       COALESCE(SUM(fare), 0) AS total_fare, COALESCE(SUM(tip), 0) AS total_tips
FROM trips
WHERE status = 'completed'
GROUP BY city, service_tier;
