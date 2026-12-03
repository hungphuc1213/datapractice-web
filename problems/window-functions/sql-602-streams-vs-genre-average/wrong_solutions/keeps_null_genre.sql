-- Expected verdict: WA
-- Bug: Forgets the genre filter -> untagged tracks form their own group
-- Bug (vi): Quên lọc thể loại → các bài chưa gắn thẻ tạo thành nhóm riêng
SELECT track_id, track_title, genre, monthly_streams,
       ROUND(AVG(monthly_streams) OVER (PARTITION BY genre), 2)                   AS genre_avg_streams,
       ROUND(monthly_streams - AVG(monthly_streams) OVER (PARTITION BY genre), 2) AS diff_from_avg
FROM tracks
WHERE monthly_streams IS NOT NULL;
