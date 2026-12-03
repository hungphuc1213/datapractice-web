-- Expected verdict: WA
-- Bug: Forgets PARTITION BY genre -> the window mixes rows of different genres
-- Bug (vi): Quên PARTITION BY genre → window trộn các dòng của nhiều thể loại
WITH genre_month AS (
    SELECT t.genre, m.month, SUM(m.streams) AS total_streams
    FROM monthly_stats m
    INNER JOIN tracks t ON t.track_id = m.track_id
    WHERE t.genre IS NOT NULL AND m.streams IS NOT NULL
    GROUP BY t.genre, m.month
)
SELECT genre, month, total_streams,
       ROUND(AVG(total_streams) OVER (ORDER BY genre, month
             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM genre_month;
