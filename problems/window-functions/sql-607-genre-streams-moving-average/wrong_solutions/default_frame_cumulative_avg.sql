-- Expected verdict: WA
-- Bug: No frame -> cumulative average since the first month of the genre
-- Bug (vi): Không có khung → trung bình lũy kế từ tháng đầu tiên của thể loại
WITH genre_month AS (
    SELECT t.genre, m.month, SUM(m.streams) AS total_streams
    FROM monthly_stats m
    INNER JOIN tracks t ON t.track_id = m.track_id
    WHERE t.genre IS NOT NULL AND m.streams IS NOT NULL
    GROUP BY t.genre, m.month
)
SELECT genre, month, total_streams,
       ROUND(AVG(total_streams) OVER (PARTITION BY genre ORDER BY month), 2) AS moving_avg_3
FROM genre_month;
