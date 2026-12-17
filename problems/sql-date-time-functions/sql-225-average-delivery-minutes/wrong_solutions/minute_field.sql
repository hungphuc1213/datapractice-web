-- Expected verdict: WA
-- Bug: EXTRACT(MINUTE FROM interval) only reads the minutes field: 1 h 05 min gives 5
-- Bug (vi): EXTRACT(MINUTE FROM interval) chỉ đọc phần phút: 1 giờ 05 phút ra 5
SELECT store, COUNT(*) AS deliveries, ROUND(AVG(EXTRACT(MINUTE FROM delivered_at - ordered_at)), 1) AS avg_minutes,
       ROUND(MAX(EXTRACT(MINUTE FROM delivered_at - ordered_at)), 1) AS max_minutes
FROM orders WHERE channel = 'delivery' AND delivered_at IS NOT NULL GROUP BY store ORDER BY store;
