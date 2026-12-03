## Approach

1. CTE: total streams per (genre, month), joining `monthly_stats` to `tracks` for the genre.
2. Moving average over the current month and the two previous rows: `AVG(total_streams) OVER (PARTITION BY genre ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
3. Use `ROWS`, not the default frame (which would give a cumulative average). Round to 2 decimals.

## Reference query

```sql
WITH genre_month AS (
    SELECT
        t.genre,
        m.month,
        SUM(m.streams) AS total_streams
    FROM monthly_stats m
    INNER JOIN tracks t
        ON t.track_id = m.track_id
    WHERE t.genre IS NOT NULL
      AND m.streams IS NOT NULL
    GROUP BY t.genre, m.month
)
SELECT
    genre,
    month,
    total_streams,
    ROUND(AVG(total_streams) OVER (
        PARTITION BY genre
        ORDER BY month
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_3
FROM genre_month;
```

## Common mistakes

- No frame → cumulative average since the first month of the genre
- Forgets PARTITION BY genre → the window mixes rows of different genres
- RANGE BETWEEN INTERVAL '2 months' PRECEDING → calendar window, wrong when months are missing

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
