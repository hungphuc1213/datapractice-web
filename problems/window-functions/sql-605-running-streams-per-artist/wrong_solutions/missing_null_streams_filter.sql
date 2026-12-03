-- Expected verdict: WA
-- Bug: Keeps rows with a NULL streams value
-- Bug (vi): Giữ các dòng có streams là NULL
SELECT t.artist_id, m.track_id, m.month, m.streams,
       SUM(m.streams) OVER (PARTITION BY t.artist_id ORDER BY m.month, m.track_id
                            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_streams
FROM monthly_stats m
INNER JOIN tracks t ON t.track_id = m.track_id;
