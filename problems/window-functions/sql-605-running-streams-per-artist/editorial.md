## Approach

1. Join `monthly_stats` to `tracks` to know the artist of each row, and drop NULL streams.
2. Running total = `SUM(streams) OVER (PARTITION BY artist_id ORDER BY month, track_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
3. Write the `ROWS` frame explicitly. The default frame is RANGE, which gives every row of the same month the same total instead of adding them one by one.

## Reference query

```sql
SELECT
    t.artist_id,
    m.track_id,
    m.month,
    m.streams,
    SUM(m.streams) OVER (
        PARTITION BY t.artist_id
        ORDER BY m.month, m.track_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_streams
FROM monthly_stats m
INNER JOIN tracks t
    ON t.track_id = m.track_id
WHERE m.streams IS NOT NULL;
```

## Common mistakes

- ORDER BY month with the default RANGE frame → rows of the same month all get the same total
- Keeps rows with a NULL streams value
- Forgets PARTITION BY → one running total across all artists

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
