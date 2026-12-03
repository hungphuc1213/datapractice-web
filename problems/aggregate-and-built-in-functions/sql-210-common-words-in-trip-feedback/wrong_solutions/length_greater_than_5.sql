-- Expected verdict: WA
-- Bug: LENGTH(word) > 5 -> drops 5-letter words
-- Bug (vi): LENGTH(word) > 5 → loại mất các từ 5 chữ cái
WITH words AS (
    SELECT f.trip_id, REGEXP_REPLACE(LOWER(w.piece), '[^a-z]', '', 'g') AS word
    FROM trip_feedback f
    CROSS JOIN LATERAL REGEXP_SPLIT_TO_TABLE(f.comment, '\s+') AS w(piece)
)
SELECT word, COUNT(*) AS occurrences, COUNT(DISTINCT trip_id) AS trip_count
FROM words
WHERE LENGTH(word) > 5
GROUP BY word
HAVING COUNT(DISTINCT trip_id) >= 2
ORDER BY occurrences DESC, trip_count DESC, word;
