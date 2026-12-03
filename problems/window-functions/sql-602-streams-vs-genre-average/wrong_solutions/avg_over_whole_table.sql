-- Expected verdict: WA
-- Bug: Uses OVER () -> compares with the catalog average instead of the genre average
-- Bug (vi): Dùng OVER () → so với trung bình toàn danh mục thay vì trung bình thể loại
SELECT track_id, track_title, genre, monthly_streams,
       ROUND(AVG(monthly_streams) OVER (), 2)                   AS genre_avg_streams,
       ROUND(monthly_streams - AVG(monthly_streams) OVER (), 2) AS diff_from_avg
FROM tracks
WHERE genre IS NOT NULL
  AND monthly_streams IS NOT NULL;
