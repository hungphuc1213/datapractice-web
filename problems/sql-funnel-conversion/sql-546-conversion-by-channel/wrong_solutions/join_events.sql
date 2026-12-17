-- Expected verdict: WA
-- Bug: joins purchase events directly: a user who bought twice counts twice
-- Bug (vi): JOIN thẳng sự kiện purchase: người mua hai lần bị đếm hai lần
SELECT u.channel, COUNT(*) AS users, COUNT(e.user_id) AS buyers, ROUND(COUNT(e.user_id) * 100.0 / COUNT(*), 1) AS conversion
FROM users u LEFT JOIN events e ON e.user_id = u.user_id AND e.event = 'purchase'
GROUP BY u.channel ORDER BY conversion DESC, u.channel;
