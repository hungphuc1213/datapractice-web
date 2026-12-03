## Approach

1. CTE 1: revenue per course from paid enrollments, joined to `courses` for track, title and instructor.
2. CTE 2: `DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC)` ranks courses inside each track; ties share a rank and the next course is not skipped.
3. In the same CTE, `SUM(revenue) OVER (PARTITION BY track)` gives the whole track's revenue for the share.
4. Keep `course_rank <= 2` and compute `share_pct = 100.0 * revenue / track_revenue` (over the whole track, not only the top courses).

## Reference query

```sql
WITH course_revenue AS (
    SELECT
        c.track,
        c.course_id,
        c.title,
        c.instructor,
        SUM(e.paid_amount) AS revenue
    FROM enrollments e
    INNER JOIN courses c
        ON c.course_id = e.course_id
    WHERE e.status = 'paid'
    GROUP BY c.track, c.course_id, c.title, c.instructor
),

ranked_courses AS (
    SELECT
        track,
        course_id,
        title,
        instructor,
        revenue,
        DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS course_rank,
        SUM(revenue) OVER (PARTITION BY track) AS track_revenue
    FROM course_revenue
)

SELECT
    track,
    course_id,
    title,
    instructor,
    revenue,
    course_rank,
    ROUND(100.0 * revenue / track_revenue, 2) AS share_pct
FROM ranked_courses
WHERE course_rank <= 2
ORDER BY track, course_rank, course_id;
```

## Common mistakes

- DENSE_RANK without PARTITION BY track → ranks courses across the whole marketplace
- RANK() → after a tie at rank 1 the next course gets rank 3 and is dropped
- Filters the top courses first, then sums → share_pct is computed over the top courses only

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
