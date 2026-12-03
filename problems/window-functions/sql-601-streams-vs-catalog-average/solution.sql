SELECT
    track_id,
    track_title,
    monthly_streams,
    ROUND(AVG(monthly_streams) OVER (), 2) AS avg_streams,
    MIN(monthly_streams) OVER ()           AS min_streams,
    MAX(monthly_streams) OVER ()           AS max_streams
FROM tracks
WHERE release_year >= 2020
  AND monthly_streams IS NOT NULL;
