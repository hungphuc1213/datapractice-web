-- Expected verdict: WA
-- Bug: SUM without COALESCE -> NULL instead of 0 for groups with no completed trip
-- Bug (vi): SUM không có COALESCE → NULL thay vì 0 với nhóm không có chuyến hoàn thành
SELECT city, service_tier, COUNT(*) AS trips_requested,
       COUNT(fare) AS trips_completed, SUM(fare) AS total_fare, SUM(tip) AS total_tips
FROM trips
GROUP BY city, service_tier;
