-- Expected verdict: WA
-- Bug: truncates each delivery to whole minutes before averaging
-- Bug (vi): cắt mỗi lần giao về số phút nguyên trước khi tính trung bình
SELECT store, COUNT(*) AS deliveries,
       ROUND(AVG(FLOOR(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60)), 1) AS avg_minutes,
       ROUND(MAX(FLOOR(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60)), 1) AS max_minutes
FROM orders WHERE channel = 'delivery' AND delivered_at IS NOT NULL GROUP BY store ORDER BY store;
