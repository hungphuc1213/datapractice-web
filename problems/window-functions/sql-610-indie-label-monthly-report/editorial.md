## Approach

1. CTE: join `monthly_stats` → `tracks` → `artists` and keep Indie artists that have a label, with known streams.
2. Cumulative streams per artist: `SUM(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
3. Previous row of the same artist: `LAG(streams)` with the same partition and order.
4. Rank the artist's rows by streams with `RANK()`, so equal streams share a rank. Sort the final result by artist, month, track.

## Reference query

```sql
WITH selected AS (
    SELECT
        a.artist_id,
        a.artist_name,
        m.month,
        t.track_id,
        t.track_title,
        m.streams
    FROM monthly_stats m
    INNER JOIN tracks t
        ON t.track_id = m.track_id
    INNER JOIN artists a
        ON a.artist_id = t.artist_id
    WHERE a.genre = 'Indie'
      AND a.label IS NOT NULL
      AND m.streams IS NOT NULL
)
SELECT
    artist_id,
    artist_name,
    month,
    track_id,
    track_title,
    streams,
    SUM(streams) OVER (
        PARTITION BY artist_id
        ORDER BY month, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_streams,
    LAG(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id) AS prev_streams,
    RANK() OVER (PARTITION BY artist_id ORDER BY streams DESC) AS streams_rank
FROM selected
ORDER BY artist_id, month, track_id;
```

## Common mistakes

- Cumulative sum ordered by month with the default RANGE frame → rows of the same month get the same total
- Forgets the label IS NOT NULL rule → independent Indie artists included
- ROW_NUMBER for streams_rank → tied rows get different ranks

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
