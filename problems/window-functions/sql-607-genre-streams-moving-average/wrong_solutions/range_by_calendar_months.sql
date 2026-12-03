-- Expected verdict: WA
-- Bug: RANGE BETWEEN INTERVAL '2 months' PRECEDING -> calendar window, wrong when months are missing
-- Bug (vi): RANGE BETWEEN INTERVAL '2 months' PRECEDING → khung theo lịch, sai khi bị thiếu tháng
WITH genre_month AS (
    SELECT t.genre, m.month, SUM(m.streams) AS total_streams
    FROM monthly_stats m
    INNER JOIN tracks t ON t.track_id = m.track_id
    WHERE t.genre IS NOT NULL AND m.streams IS NOT NULL
    GROUP BY t.genre, m.month
)
SELECT genre, month, total_streams,
       ROUND(AVG(total_streams) OVER (PARTITION BY genre ORDER BY month
             RANGE BETWEEN INTERVAL '2 months' PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM genre_month;
