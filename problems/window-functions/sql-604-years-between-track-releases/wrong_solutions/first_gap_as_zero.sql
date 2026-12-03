-- Expected verdict: WA
-- Bug: COALESCE turns the missing gap of the first track into 0 (NULL is not 0)
-- Bug (vi): COALESCE biến khoảng cách bị thiếu của bài đầu tiên thành 0 (NULL không phải 0)
SELECT track_id, track_title, artist_id, release_year,
       LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS prev_release_year,
       COALESCE(release_year
         - LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id), 0) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
