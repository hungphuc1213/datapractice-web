-- Expected verdict: WA
-- Bug: ORDER BY month with the default RANGE frame -> rows of the same month all get the same total
-- Bug (vi): ORDER BY month với khung RANGE mặc định → các dòng cùng tháng đều có cùng một tổng
SELECT t.artist_id, m.track_id, m.month, m.streams,
       SUM(m.streams) OVER (PARTITION BY t.artist_id ORDER BY m.month) AS running_streams
FROM monthly_stats m
INNER JOIN tracks t ON t.track_id = m.track_id
WHERE m.streams IS NOT NULL;
