-- Expected verdict: WA
-- Bug: MIN / MAX use PARTITION BY genre instead of OVER () -> per-genre extremes, not catalog-wide
-- Bug (vi): MIN / MAX dùng PARTITION BY genre thay vì OVER () → cực trị theo thể loại, không phải toàn danh mục
SELECT track_id, track_title, monthly_streams,
       ROUND(AVG(monthly_streams) OVER (), 2)             AS avg_streams,
       MIN(monthly_streams) OVER (PARTITION BY genre)     AS min_streams,
       MAX(monthly_streams) OVER (PARTITION BY genre)     AS max_streams
FROM tracks
WHERE release_year >= 2020
  AND monthly_streams IS NOT NULL;
