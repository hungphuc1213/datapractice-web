-- Expected verdict: WA
-- Bug: Cumulative sum ordered by month with the default RANGE frame -> rows of the same month get the same total
-- Bug (vi): Tổng lũy kế sắp theo tháng với khung RANGE mặc định → các dòng cùng tháng có cùng một tổng
WITH selected AS (
    SELECT a.artist_id, a.artist_name, m.month, t.track_id, t.track_title, m.streams
    FROM monthly_stats m
    INNER JOIN tracks t ON t.track_id = m.track_id
    INNER JOIN artists a ON a.artist_id = t.artist_id
    WHERE a.genre = 'Indie'
      AND a.label IS NOT NULL
      AND m.streams IS NOT NULL
)
SELECT artist_id, artist_name, month, track_id, track_title, streams,
       SUM(streams) OVER (PARTITION BY artist_id ORDER BY month) AS cumulative_streams,
       LAG(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id) AS prev_streams,
       RANK() OVER (PARTITION BY artist_id ORDER BY streams DESC) AS streams_rank
FROM selected
ORDER BY artist_id, month, track_id;
