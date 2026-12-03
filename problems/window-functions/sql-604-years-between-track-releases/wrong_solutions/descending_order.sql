-- Expected verdict: WA
-- Bug: Orders by year DESC -> LAG returns the next (later) track and gaps become negative
-- Bug (vi): Sắp theo năm DESC → LAG trả về bài kế tiếp (muộn hơn) và khoảng cách bị âm
SELECT track_id, track_title, artist_id, release_year,
       LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year DESC, track_id) AS prev_release_year,
       release_year
         - LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year DESC, track_id) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
