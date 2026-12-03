-- Expected verdict: WA
-- Bug: LAST_VALUE without a frame -> returns the current track instead of the shortest
-- Bug (vi): LAST_VALUE không có khung → trả về bài hiện tại thay vì bài ngắn nhất
SELECT track_id, track_title, artist_id, length_sec,
       FIRST_VALUE(track_title) OVER (PARTITION BY artist_id ORDER BY length_sec DESC, track_id) AS longest_title,
       LAST_VALUE(track_title)  OVER (PARTITION BY artist_id ORDER BY length_sec DESC, track_id) AS shortest_title
FROM tracks
WHERE length_sec IS NOT NULL;
