-- Expected verdict: WA
-- Bug: Forgets the 'at least 2 tracks' rule
-- Bug (vi): Quên quy tắc 'ít nhất 2 bài'
SELECT t.track_id, t.track_title, a.label, t.monthly_streams,
       LEAD(t.track_title)     OVER (PARTITION BY a.label ORDER BY t.monthly_streams DESC, t.track_id) AS next_title,
       LEAD(t.monthly_streams) OVER (PARTITION BY a.label ORDER BY t.monthly_streams DESC, t.track_id) AS next_streams,
       t.monthly_streams
         - LEAD(t.monthly_streams) OVER (PARTITION BY a.label ORDER BY t.monthly_streams DESC, t.track_id) AS streams_drop,
       ROUND(100.0 * t.monthly_streams / SUM(t.monthly_streams) OVER (PARTITION BY a.label), 2) AS pct_of_label
FROM tracks t
INNER JOIN artists a ON a.artist_id = t.artist_id
WHERE a.label IS NOT NULL
  AND t.monthly_streams IS NOT NULL;
