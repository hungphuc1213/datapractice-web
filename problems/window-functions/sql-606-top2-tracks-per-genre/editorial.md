## Approach

1. In a CTE, number the tracks inside each genre: `ROW_NUMBER() OVER (PARTITION BY genre ORDER BY monthly_streams DESC, track_id)`.
2. Remove NULL streams first: in PostgreSQL NULL sorts first in DESC order and would take the top positions.
3. Keep `position <= 2` in the outer query (a window function cannot be filtered in the same WHERE). `ROW_NUMBER` guarantees exactly two rows per genre even with ties.

## Reference query

```sql
WITH ranked AS (
    SELECT
        genre,
        track_id,
        track_title,
        monthly_streams,
        ROW_NUMBER() OVER (PARTITION BY genre ORDER BY monthly_streams DESC, track_id) AS position
    FROM tracks
    WHERE genre IS NOT NULL
      AND monthly_streams IS NOT NULL
)
SELECT genre, position, track_id, track_title, monthly_streams
FROM ranked
WHERE position <= 2
ORDER BY genre, position;
```

## Common mistakes

- ORDER BY ... LIMIT 2 → top 2 of the whole catalog, not per genre
- No NULL filter on monthly_streams → NULLs sort first with DESC in PostgreSQL and take the top slots
- RANK instead of ROW_NUMBER → more than 2 tracks when streams are tied

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
