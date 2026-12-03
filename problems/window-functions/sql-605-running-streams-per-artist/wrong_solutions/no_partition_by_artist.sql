-- Expected verdict: WA
-- Bug: Forgets PARTITION BY -> one running total across all artists
-- Bug (vi): Quên PARTITION BY → một tổng lũy kế chung cho mọi nghệ sĩ
SELECT t.artist_id, m.track_id, m.month, m.streams,
       SUM(m.streams) OVER (ORDER BY m.month, m.track_id
                            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_streams
FROM monthly_stats m
INNER JOIN tracks t ON t.track_id = m.track_id
WHERE m.streams IS NOT NULL;
