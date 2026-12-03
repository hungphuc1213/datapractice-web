## Approach

1. Ignore tracks without a length. Order each artist's tracks by `length_sec DESC, track_id` (track_id decides ties).
2. `FIRST_VALUE(track_title)` over that order is the longest track; `LAST_VALUE(track_title)` is the shortest.
3. LAST_VALUE needs the full frame `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`. With the default frame the window ends at the current row, so LAST_VALUE would just return the current track.

## Reference query

```sql
SELECT
    track_id,
    track_title,
    artist_id,
    length_sec,
    FIRST_VALUE(track_title) OVER (
        PARTITION BY artist_id
        ORDER BY length_sec DESC, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS longest_title,
    LAST_VALUE(track_title) OVER (
        PARTITION BY artist_id
        ORDER BY length_sec DESC, track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS shortest_title
FROM tracks
WHERE length_sec IS NOT NULL;
```

## Common mistakes

- Orders by length ASC and swaps the functions → tie-breaker picks a different track on equal lengths
- LAST_VALUE without a frame → returns the current track instead of the shortest
- Keeps NULL lengths → they sort first with DESC and become the 'longest' track

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
