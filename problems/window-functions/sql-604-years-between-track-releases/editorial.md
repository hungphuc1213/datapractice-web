## Approach

1. Ignore tracks without a release year.
2. `LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id)` returns the year of the same artist's previous track.
3. The gap is `release_year - LAG(...)`. The first track of each artist has no previous track, so both values stay NULL (do not replace them with 0).

## Reference query

```sql
SELECT
    track_id,
    track_title,
    artist_id,
    release_year,
    LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS prev_release_year,
    release_year
      - LAG(release_year) OVER (PARTITION BY artist_id ORDER BY release_year, track_id) AS years_since_prev
FROM tracks
WHERE release_year IS NOT NULL;
```

## Common mistakes

- Orders by year DESC → LAG returns the next (later) track and gaps become negative
- COALESCE turns the missing gap of the first track into 0 (NULL is not 0)
- Forgets PARTITION BY → previous track taken from another artist

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
