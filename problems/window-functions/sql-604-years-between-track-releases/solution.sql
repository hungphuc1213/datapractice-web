SELECT
    track_id,
    track_title,
    artist_id,
    release_year,
    LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS prev_release_year,
    release_year
      - LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
