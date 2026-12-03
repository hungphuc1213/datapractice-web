-- Expected verdict: WA
-- Bug: counts events instead of users (a user with 2 lessons counts twice)
-- Bug (vi): đếm sự kiện thay vì người dùng (người có 2 bài học bị tính 2 lần)
SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(e.user_id) AS activated,
       ROUND(COUNT(e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
FROM installs i LEFT JOIN events e ON e.user_id = i.user_id AND e.event_name = 'first_lesson_completed'
     AND e.event_date BETWEEN i.install_date AND i.install_date + 3
GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
