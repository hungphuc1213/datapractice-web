-- Expected verdict: WA
-- Bug: an inner join drops the channel without buyers
-- Bug (vi): INNER JOIN làm mất kênh không có người mua
WITH b AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase')
SELECT u.channel, COUNT(*) AS users, COUNT(b.user_id) AS buyers, ROUND(COUNT(b.user_id) * 100.0 / COUNT(*), 1) AS conversion
FROM users u JOIN b ON b.user_id = u.user_id GROUP BY u.channel ORDER BY conversion DESC, u.channel;
