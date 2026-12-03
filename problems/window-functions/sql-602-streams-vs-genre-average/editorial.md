## Approach

1. Remove tracks without a genre or without streams.
2. `AVG(monthly_streams) OVER (PARTITION BY genre)` computes the average inside each genre and repeats it on every track of that genre.
3. The difference is `monthly_streams - genre average` (positive = above average). Round both to 2 decimals.

## Reference query

```sql
SELECT
    track_id,
    track_title,
    genre,
    monthly_streams,
    ROUND(AVG(monthly_streams) OVER (PARTITION BY genre), 2)                   AS genre_avg_streams,
    ROUND(monthly_streams - AVG(monthly_streams) OVER (PARTITION BY genre), 2) AS diff_from_avg
FROM tracks
WHERE genre IS NOT NULL
  AND monthly_streams IS NOT NULL;
```

## Common mistakes

- Uses OVER () → compares with the catalog average instead of the genre average
- Forgets the genre filter → untagged tracks form their own group
- Difference computed as average minus streams (sign flipped)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
