## Approach

1. Inner query: the learners who have a **paid** enrollment in the Data track.
2. Outer query: all paid enrollments of those learners, using `learner_id IN (subquery)`.
3. `IN` returns each enrollment once. An INNER JOIN to the learner list could repeat enrollments when a learner has several Data enrollments.
4. Sort by learner, then enrollment.

## Reference query

```sql
SELECT
    enrollment_id,
    learner_id,
    track,
    paid_amount,
    enrolled_on
FROM enrollments
WHERE status = 'paid'
  AND learner_id IN (
        SELECT learner_id
        FROM enrollments
        WHERE track = 'Data'
          AND status = 'paid'
  )
ORDER BY learner_id, enrollment_id;
```

## Common mistakes

- INNER JOIN to the Data enrollments instead of IN → enrollments are repeated for learners with several Data enrollments
- Filters track in the outer query → returns only the Data enrollments, not the full history
- The subquery does not filter status → learners whose Data enrollments were all refunded slip in

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
