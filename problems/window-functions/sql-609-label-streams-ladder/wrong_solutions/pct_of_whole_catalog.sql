-- Expected verdict: WA
-- Bug: SUM(...) OVER () -> share of all signed tracks instead of the label
-- Bug (vi): SUM(...) OVER () → tỉ trọng trên mọi bài đã ký hợp đồng thay vì trên hãng
WITH signed AS (
    SELECT t.track_id, t.track_title, a.label, t.monthly_streams,
           COUNT(*) OVER (PARTITION BY a.label) AS tracks_in_label
    FROM tracks t
    INNER JOIN artists a ON a.artist_id = t.artist_id
    WHERE a.label IS NOT NULL AND t.monthly_streams IS NOT NULL
)
SELECT track_id, track_title, label, monthly_streams,
       LEAD(track_title)     OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_title,
       LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_streams,
       monthly_streams - LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS streams_drop,
       ROUND(100.0 * monthly_streams / SUM(monthly_streams) OVER (), 2) AS pct_of_label
FROM signed
WHERE tracks_in_label >= 2;
