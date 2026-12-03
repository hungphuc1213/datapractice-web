-- Expected verdict: WA
-- Bug: RANK instead of ROW_NUMBER -> more than 2 tracks when streams are tied
-- Bug (vi): RANK thay cho ROW_NUMBER → nhiều hơn 2 bài khi lượt nghe bằng nhau
WITH ranked AS (
    SELECT genre, track_id, track_title, monthly_streams,
           RANK() OVER (PARTITION BY genre ORDER BY monthly_streams DESC) AS position
    FROM tracks
    WHERE genre IS NOT NULL
      AND monthly_streams IS NOT NULL
)
SELECT genre, position, track_id, track_title, monthly_streams
FROM ranked
WHERE position <= 2
ORDER BY genre, position, track_id;
