## Approach

1. CTE: tracks of signed artists (label not NULL) with streams, plus `COUNT(*) OVER (PARTITION BY label)` = how many tracks the label has.
2. Keep labels with at least 2 tracks.
3. Inside each label, ordered by streams from high to low, `LEAD(track_title)` and `LEAD(monthly_streams)` read the **next** track down the ladder; the drop is the current streams minus the next.
4. Share of the label: `100.0 * monthly_streams / SUM(monthly_streams) OVER (PARTITION BY label)`, rounded to 2 decimals.

## Reference query

```sql
WITH signed AS (
    SELECT
        t.track_id,
        t.track_title,
        a.label,
        t.monthly_streams,
        COUNT(*) OVER (PARTITION BY a.label) AS tracks_in_label
    FROM tracks t
    INNER JOIN artists a
        ON a.artist_id = t.artist_id
    WHERE a.label IS NOT NULL
      AND t.monthly_streams IS NOT NULL
)
SELECT
    track_id,
    track_title,
    label,
    monthly_streams,
    LEAD(track_title)     OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_title,
    LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS next_streams,
    monthly_streams
      - LEAD(monthly_streams) OVER (PARTITION BY label ORDER BY monthly_streams DESC, track_id) AS streams_drop,
    ROUND(100.0 * monthly_streams / SUM(monthly_streams) OVER (PARTITION BY label), 2) AS pct_of_label
FROM signed
WHERE tracks_in_label >= 2;
```

## Common mistakes

- Forgets the 'at least 2 tracks' rule
- Orders by streams ASC → LEAD returns the next bigger track, drops are negative
- SUM(...) OVER () → share of all signed tracks instead of the label

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
