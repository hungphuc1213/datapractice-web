## Approach

1. Inside a derived table (a subquery in FROM), aggregate paid enrollments per learner: count and total amount.
2. Join the derived table to `learners` to get the names.
3. Filter on the **aggregated** values: at least 3 paid enrollments and a total of at least 200 (`>=`).
4. Filtering `paid_amount >= 200` per enrollment before aggregating would answer a different question.

## Reference query

```sql
SELECT
    l.learner_id,
    l.full_name,
    s.paid_enrollments,
    s.total_paid
FROM (
    SELECT
        learner_id,
        COUNT(*) AS paid_enrollments,
        SUM(paid_amount) AS total_paid
    FROM enrollments
    WHERE status = 'paid'
      AND learner_id IS NOT NULL
    GROUP BY learner_id
) AS s
INNER JOIN learners l
    ON l.learner_id = s.learner_id
WHERE s.paid_enrollments >= 3
  AND s.total_paid >= 200
ORDER BY l.learner_id;
```

## Common mistakes

- Puts paid_amount >= 200 on individual enrollments (WHERE) instead of on the aggregated total
- Total_paid > 200 → learners who paid exactly 200 USD are lost
- Forgets status = 'paid' → refunded enrollments are counted and summed

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
