## Approach

1. Join `ratings` to `tracks` for the titles and keep reliable scores only: not NULL and at least 50 votes.
2. Rank with three functions over the same order (`avg_score DESC`):
3. `ROW_NUMBER()` gives 1, 2, 3... with no ties, so add `track_id` to the ORDER BY to make it deterministic; `RANK()` gives ties the same number and then skips (1, 1, 3); `DENSE_RANK()` gives ties the same number without skipping (1, 1, 2).

## Reference query

```sql
SELECT
    t.track_id,
    t.track_title,
    r.avg_score,
    ROW_NUMBER() OVER (ORDER BY r.avg_score DESC, t.track_id) AS row_num,
    RANK()       OVER (ORDER BY r.avg_score DESC)             AS score_rank,
    DENSE_RANK() OVER (ORDER BY r.avg_score DESC)             AS score_dense_rank
FROM ratings r
INNER JOIN tracks t
    ON t.track_id = r.track_id
WHERE r.avg_score IS NOT NULL
  AND r.votes >= 50;
```

## Common mistakes

- Forgets the votes >= 50 rule → extra tracks take positions
- RANK and DENSE_RANK assigned to the wrong columns
- ROW_NUMBER tie-breaker on track_title instead of track_id

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
