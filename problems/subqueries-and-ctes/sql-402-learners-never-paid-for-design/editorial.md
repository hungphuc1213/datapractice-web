## Approach

1. Start from `learners` and keep those for whom a paid Design enrollment does **not** exist: `WHERE NOT EXISTS (SELECT 1 FROM enrollments e WHERE e.learner_id = l.learner_id AND e.track = 'Design' AND e.status = 'paid')`.
2. Learners whose Design enrollments were all refunded have never paid, so they must stay in the result: the status filter belongs inside the subquery.
3. Prefer NOT EXISTS over NOT IN: `enrollments.learner_id` contains NULL (gift codes), and NOT IN would return 0 rows.

## Reference query

```sql
SELECT
    l.learner_id,
    l.full_name
FROM learners l
WHERE NOT EXISTS (
    SELECT 1
    FROM enrollments e
    WHERE e.learner_id = l.learner_id
      AND e.track = 'Design'
      AND e.status = 'paid'
)
ORDER BY l.learner_id;
```

## Common mistakes

- Ignores status → learners whose Design enrollments were all refunded are wrongly excluded
- LEFT JOIN + WHERE track <> 'Design' → Design buyers who also bought other tracks slip in
- NOT IN with a subquery that returns NULL (gift-code seats) → 0 rows

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
