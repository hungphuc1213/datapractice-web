-- Expected verdict: WA
-- Bug: ignores the 3-day window
-- Bug (vi): bỏ qua cửa sổ 3 ngày
SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(DISTINCT e.user_id) AS activated,
       ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
FROM installs i LEFT JOIN events e ON e.user_id = i.user_id AND e.event_name = 'first_lesson_completed'
GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
