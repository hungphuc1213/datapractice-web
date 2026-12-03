-- Expected verdict: WA
-- Bug: No NULL filter on monthly_streams -> NULLs sort first with DESC in PostgreSQL and take the top slots
-- Bug (vi): Không lọc NULL ở monthly_streams → NULL đứng đầu khi sắp DESC trong PostgreSQL và chiếm các vị trí top
WITH ranked AS (
    SELECT genre, track_id, track_title, monthly_streams,
           ROW_NUMBER() OVER (PARTITION BY genre ORDER BY monthly_streams DESC, track_id) AS position
    FROM tracks
    WHERE genre IS NOT NULL
)
SELECT genre, position, track_id, track_title, monthly_streams
FROM ranked
WHERE position <= 2
ORDER BY genre, position;
