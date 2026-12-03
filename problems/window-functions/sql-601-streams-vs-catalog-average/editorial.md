## Approach

1. Filter the rows first: tracks released from 2020 with a known `monthly_streams`. Window functions run **after** WHERE, so they only see these rows.
2. `AVG(monthly_streams) OVER ()` puts the average of all remaining rows on every row; the empty `OVER ()` means one window = the whole result.
3. Do the same with `MIN(...) OVER ()` and `MAX(...) OVER ()`, and round the average to 2 decimals.
4. Unlike GROUP BY, a window function keeps every track as its own row.

## Reference query

```sql
SELECT
    track_id,
    track_title,
    monthly_streams,
    ROUND(AVG(monthly_streams) OVER (), 2) AS avg_streams,
    MIN(monthly_streams) OVER ()           AS min_streams,
    MAX(monthly_streams) OVER ()           AS max_streams
FROM tracks
WHERE release_year >= 2020
  AND monthly_streams IS NOT NULL;
```

## Common mistakes

- MIN / MAX use PARTITION BY genre instead of OVER () → per-genre extremes, not catalog-wide
- Keeps tracks with a NULL monthly_streams
- Catalog figures computed over the whole table (old tracks included) instead of the filtered rows

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
