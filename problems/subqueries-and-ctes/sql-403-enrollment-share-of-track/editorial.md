## Approach

1. For each paid enrollment, compute its track total with a correlated subquery in SELECT: `SUM(paid_amount)` of paid enrollments **of the same track**.
2. Share = `100.0 * paid_amount / track_total`; the `100.0` avoids integer division. Round to 2 decimals.
3. Filter paid enrollments in both the outer query and the subqueries, otherwise refunded enrollments inflate the total.

## Reference query

```sql
SELECT
    e.enrollment_id,
    e.track,
    e.paid_amount,
    (
        SELECT SUM(e2.paid_amount)
        FROM enrollments e2
        WHERE e2.track = e.track
          AND e2.status = 'paid'
    ) AS track_total,
    ROUND(100.0 * e.paid_amount / (
        SELECT SUM(e3.paid_amount)
        FROM enrollments e3
        WHERE e3.track = e.track
          AND e3.status = 'paid'
    ), 2) AS pct_of_track
FROM enrollments e
WHERE e.status = 'paid'
ORDER BY e.track, e.enrollment_id;
```

## Common mistakes

- 100 * paid_amount / total with integers → the percentage is truncated (33 instead of 33.33)
- Non-correlated subquery → divides by the revenue of the whole marketplace, not of the track
- The subquery does not filter status → refunded enrollments inflate track_total

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
