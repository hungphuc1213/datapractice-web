-- Expected verdict: WA
-- Bug: ROW_NUMBER for streams_rank -> tied rows get different ranks
-- Bug (vi): ROW_NUMBER cho streams_rank → các dòng bằng nhau bị khác hạng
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
       SUM(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id
                          ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_streams,
       LAG(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id) AS prev_streams,
       ROW_NUMBER() OVER (PARTITION BY artist_id ORDER BY streams DESC, month, track_id) AS streams_rank
FROM selected
ORDER BY artist_id, month, track_id;
