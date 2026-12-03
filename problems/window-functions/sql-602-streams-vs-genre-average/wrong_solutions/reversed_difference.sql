-- Expected verdict: WA
-- Bug: Difference computed as average minus streams (sign flipped)
-- Bug (vi): Chênh lệch tính bằng trung bình trừ lượt nghe (bị đảo dấu)
SELECT track_id, track_title, genre, monthly_streams,
       ROUND(AVG(monthly_streams) OVER (PARTITION BY genre), 2)                   AS genre_avg_streams,
       ROUND(AVG(monthly_streams) OVER (PARTITION BY genre) - monthly_streams, 2) AS diff_from_avg
FROM tracks
WHERE genre IS NOT NULL
  AND monthly_streams IS NOT NULL;
