-- Expected verdict: WA
-- Bug: divides by users who visited instead of all users of the channel
-- Bug (vi): chia cho số người có visit thay vì mọi người của kênh
WITH b AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase'), v AS (SELECT DISTINCT user_id FROM events WHERE event = 'visit')
SELECT u.channel, COUNT(*) AS users, COUNT(b.user_id) AS buyers, ROUND(COUNT(b.user_id) * 100.0 / NULLIF(COUNT(v.user_id), 0), 1) AS conversion
FROM users u LEFT JOIN b ON b.user_id = u.user_id LEFT JOIN v ON v.user_id = u.user_id GROUP BY u.channel ORDER BY conversion DESC, u.channel;
