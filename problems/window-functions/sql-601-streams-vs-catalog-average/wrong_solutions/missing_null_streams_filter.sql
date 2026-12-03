-- Expected verdict: WA
-- Bug: Keeps tracks with a NULL monthly_streams
-- Bug (vi): Giữ các bài có monthly_streams là NULL
SELECT track_id, track_title, monthly_streams,
       ROUND(AVG(monthly_streams) OVER (), 2) AS avg_streams,
       MIN(monthly_streams) OVER ()           AS min_streams,
       MAX(monthly_streams) OVER ()           AS max_streams
FROM tracks
WHERE release_year >= 2020;
