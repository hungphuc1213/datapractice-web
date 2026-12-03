-- Expected verdict: WA
-- Bug: ORDER BY ... LIMIT 2 -> top 2 of the whole catalog, not per genre
-- Bug (vi): ORDER BY ... LIMIT 2 → top 2 của toàn danh mục, không phải theo thể loại
SELECT genre,
       ROW_NUMBER() OVER (ORDER BY monthly_streams DESC, track_id) AS position,
       track_id, track_title, monthly_streams
FROM tracks
WHERE genre IS NOT NULL
  AND monthly_streams IS NOT NULL
ORDER BY monthly_streams DESC, track_id
LIMIT 2;
