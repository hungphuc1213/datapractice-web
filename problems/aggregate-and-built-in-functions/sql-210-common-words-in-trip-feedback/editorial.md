## Approach

1. Split each comment into words: `REGEXP_SPLIT_TO_TABLE(comment, '\s+')` returns one row per word (used with `CROSS JOIN LATERAL`).
2. Normalise each word: `LOWER` first, then remove every non-letter with `REGEXP_REPLACE(..., '[^a-z]', '', 'g')`.
3. Keep words of at least 5 letters, then group by word.
4. `COUNT(*)` gives occurrences; `COUNT(DISTINCT trip_id)` gives how many trips used the word. Keep words seen in at least 2 trips (`HAVING`).

## Reference query

```sql
WITH words AS (
    SELECT
        f.trip_id,
        REGEXP_REPLACE(LOWER(w.piece), '[^a-z]', '', 'g') AS word
    FROM trip_feedback f
    CROSS JOIN LATERAL REGEXP_SPLIT_TO_TABLE(f.comment, '\s+') AS w(piece)
)
SELECT
    word,
    COUNT(*)                AS occurrences,
    COUNT(DISTINCT trip_id) AS trip_count
FROM words
WHERE LENGTH(word) >= 5
GROUP BY word
HAVING COUNT(DISTINCT trip_id) >= 2
ORDER BY occurrences DESC, trip_count DESC, word;
```

## Common mistakes

- LENGTH(word) > 5 → drops 5-letter words
- Removes non a-z characters before LOWER → capital letters are stripped ('Driver' → 'river')
- COUNT(trip_id) without DISTINCT → repeated words / several comments per trip are counted many times

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
