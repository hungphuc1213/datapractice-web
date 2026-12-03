-- Expected verdict: WA
-- Bug: Forgets PARTITION BY -> previous track taken from another artist
-- Bug (vi): Quên PARTITION BY → bài liền trước bị lấy từ nghệ sĩ khác
SELECT track_id, track_title, artist_id, release_year,
       LAG(release_year) OVER (ORDER BY release_year, track_id) AS prev_release_year,
       release_year - LAG(release_year) OVER (ORDER BY release_year, track_id) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
