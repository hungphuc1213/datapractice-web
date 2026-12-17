-- Expected verdict: WA
-- Bug: averages instead of taking the median
-- Bug (vi): lấy trung bình thay vì trung vị
WITH f AS (SELECT user_id, MIN(event_time) FILTER (WHERE event = 'visit') AS first_visit, MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
           FROM events GROUP BY user_id)
SELECT u.channel, COUNT(*) AS buyers, ROUND(AVG(EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600), 1) AS median_hours
FROM f JOIN users u ON u.user_id = f.user_id WHERE f.first_purchase IS NOT NULL GROUP BY u.channel ORDER BY u.channel;
