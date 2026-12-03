-- Expected verdict: WA
-- Bug: Catalog figures computed over the whole table (old tracks included) instead of the filtered rows
-- Bug (vi): Các con số danh mục tính trên cả bảng (gồm cả bài cũ) thay vì trên các dòng đã lọc
SELECT track_id, track_title, monthly_streams,
       (SELECT ROUND(AVG(monthly_streams), 2) FROM tracks) AS avg_streams,
       (SELECT MIN(monthly_streams) FROM tracks)           AS min_streams,
       (SELECT MAX(monthly_streams) FROM tracks)           AS max_streams
FROM tracks
WHERE release_year >= 2020
  AND monthly_streams IS NOT NULL;
