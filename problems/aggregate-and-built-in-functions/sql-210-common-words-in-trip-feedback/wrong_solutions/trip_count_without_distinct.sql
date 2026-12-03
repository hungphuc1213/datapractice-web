-- Expected verdict: WA
-- Bug: COUNT(trip_id) without DISTINCT -> repeated words / several comments per trip are counted many times
-- Bug (vi): COUNT(trip_id) không có DISTINCT → từ lặp lại / nhiều bình luận cho một chuyến bị đếm nhiều lần
WITH words AS (
    SELECT f.trip_id, REGEXP_REPLACE(LOWER(w.piece), '[^a-z]', '', 'g') AS word
    FROM trip_feedback f
    CROSS JOIN LATERAL REGEXP_SPLIT_TO_TABLE(f.comment, '\s+') AS w(piece)
)
SELECT word, COUNT(*) AS occurrences, COUNT(trip_id) AS trip_count
FROM words
WHERE LENGTH(word) >= 5
GROUP BY word
HAVING COUNT(trip_id) >= 2
ORDER BY occurrences DESC, trip_count DESC, word;
