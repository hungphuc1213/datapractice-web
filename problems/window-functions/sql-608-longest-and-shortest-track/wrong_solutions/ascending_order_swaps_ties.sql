-- Expected verdict: WA
-- Bug: Orders by length ASC and swaps the functions -> tie-breaker picks a different track on equal lengths
-- Bug (vi): Sắp theo độ dài ASC và đổi chỗ hai hàm → khi độ dài bằng nhau, cách phân định chọn sai bài
SELECT track_id, track_title, artist_id, length_sec,
       LAST_VALUE(track_title) OVER (PARTITION BY artist_id ORDER BY length_sec, track_id
            ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS longest_title,
       FIRST_VALUE(track_title) OVER (PARTITION BY artist_id ORDER BY length_sec, track_id
            ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS shortest_title
FROM tracks
WHERE length_sec IS NOT NULL;
