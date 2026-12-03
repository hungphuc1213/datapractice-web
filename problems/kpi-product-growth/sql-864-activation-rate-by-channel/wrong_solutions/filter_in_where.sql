-- Expected verdict: WA
-- Bug: puts the event filter in WHERE: users without the event disappear from installs
-- Bug (vi): đặt điều kiện sự kiện ở WHERE: người không có sự kiện biến mất khỏi installs
SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(DISTINCT e.user_id) AS activated,
       ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
FROM installs i LEFT JOIN events e ON e.user_id = i.user_id
WHERE e.event_name = 'first_lesson_completed' AND e.event_date BETWEEN i.install_date AND i.install_date + 3
GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
