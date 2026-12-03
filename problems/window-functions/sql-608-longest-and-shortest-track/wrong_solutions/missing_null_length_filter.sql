-- Expected verdict: WA
-- Bug: Keeps NULL lengths -> they sort first with DESC and become the 'longest' track
-- Bug (vi): Giữ độ dài NULL → chúng đứng đầu khi sắp DESC và trở thành bài 'dài nhất'
SELECT track_id, track_title, artist_id, length_sec,
       FIRST_VALUE(track_title) OVER (PARTITION BY artist_id ORDER BY length_sec DESC, track_id
            ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS longest_title,
       LAST_VALUE(track_title) OVER (PARTITION BY artist_id ORDER BY length_sec DESC, track_id
            ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS shortest_title
FROM tracks;
