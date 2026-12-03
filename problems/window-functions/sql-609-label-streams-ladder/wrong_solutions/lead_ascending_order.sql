-- Expected verdict: WA
-- Bug: Orders by streams ASC -> LEAD returns the next bigger track, drops are negative
-- Bug (vi): Sắp theo lượt nghe ASC → LEAD trả về bài lớn hơn kế tiếp, mức giảm bị âm
WITH signed AS (
    SELECT t.track_id, t.track_title, a.label, t.monthly_streams,
           COUNT(*) OVER (PARTITION BY a.label) AS tracks_in_label
    FROM tracks t
    INNER JOIN artists a ON a.artist_id = t.artist_id
    WHERE a.label IS NOT NULL AND t.monthly_streams IS NOT NULL
)
SELECT track_id, track_title, label, monthly_streams,
       LEAD(track_title)     OVER (PARTITION BY label ORDER BY monthly_streams, track_id) AS next_title,
       LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams, track_id) AS next_streams,
       monthly_streams - LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams, track_id) AS streams_drop,
       ROUND(100.0 * monthly_streams / SUM(monthly_streams) OVER (PARTITION BY label), 2) AS pct_of_label
FROM signed
WHERE tracks_in_label >= 2;
