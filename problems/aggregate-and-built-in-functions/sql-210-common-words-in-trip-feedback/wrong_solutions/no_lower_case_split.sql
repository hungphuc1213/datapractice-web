-- Expected verdict: WA
-- Bug: removes non a-z characters before LOWER -> capital letters are stripped ('Driver' -> 'river')
-- Bug (vi): Xóa ký tự ngoài a-z trước khi LOWER → chữ in hoa bị xóa mất ('Driver' → 'river')
WITH words AS (
    SELECT f.trip_id, LOWER(REGEXP_REPLACE(w.piece, '[^a-z]', '', 'g')) AS word
    FROM trip_feedback f
    CROSS JOIN LATERAL REGEXP_SPLIT_TO_TABLE(f.comment, '\s+') AS w(piece)
)
SELECT word, COUNT(*) AS occurrences, COUNT(DISTINCT trip_id) AS trip_count
FROM words
WHERE LENGTH(word) >= 5
GROUP BY word
HAVING COUNT(DISTINCT trip_id) >= 2
ORDER BY occurrences DESC, trip_count DESC, word;
