# Subqueries & CTEs

Many questions need a number you must compute first: "rides above the **average** fare", "learners who **never** paid", "the **top 2** courses per track". A **subquery** is a query inside another query; a **CTE** (`WITH`) gives that inner query a name so the whole thing reads top to bottom.

Example: `enrollments(enrollment_id, learner_id, course_id, track, paid_amount, enrolled_at)`.

## 1. Scalar subquery: one value

A subquery that returns exactly one row and one column can be used like a number:

```sql
SELECT enrollment_id, paid_amount
FROM enrollments
WHERE paid_amount > (SELECT AVG(paid_amount) FROM enrollments);
```

You cannot write `WHERE paid_amount > AVG(paid_amount)`: aggregates are not allowed in WHERE.

It also works in SELECT, for a "share of total" column:

```sql
SELECT track, SUM(paid_amount) AS revenue,
       ROUND(100.0 * SUM(paid_amount) / (SELECT SUM(paid_amount) FROM enrollments), 1) AS pct_of_total
FROM enrollments
GROUP BY track;
```

## 2. Correlated subquery: compare to your own group

A correlated subquery references the outer row, so it is re-evaluated per row:

```sql
-- Enrollments paid above the average of THEIR learner
SELECT e.enrollment_id, e.learner_id, e.paid_amount
FROM enrollments e
WHERE e.paid_amount > (
  SELECT AVG(x.paid_amount) FROM enrollments x WHERE x.learner_id = e.learner_id
);
```

The `x.learner_id = e.learner_id` link is what makes it "per learner". Forgetting it compares against the global average.

## 3. IN / EXISTS / NOT EXISTS

```sql
-- Enrollments of learners in the 'data' track
SELECT * FROM enrollments
WHERE learner_id IN (SELECT learner_id FROM learners WHERE track = 'data');

-- Learners who never paid for a design course
SELECT l.learner_id
FROM learners l
WHERE NOT EXISTS (
  SELECT 1 FROM enrollments e
  WHERE e.learner_id = l.learner_id AND e.track = 'design' AND e.paid_amount > 0
);
```

- `EXISTS` only checks whether at least one row exists; `SELECT 1` is a convention.
- Prefer `NOT EXISTS` to `NOT IN`: `NOT IN` returns nothing if the subquery yields a NULL.

## 4. Derived table: a subquery in FROM

```sql
SELECT AVG(courses) AS avg_courses_per_committed_learner
FROM (
  SELECT learner_id, COUNT(*) AS courses
  FROM enrollments
  GROUP BY learner_id
  HAVING COUNT(*) >= 3
) AS committed;               -- an alias is required
```

Two-step aggregation ("average of per-learner counts") always needs this shape (or a CTE).

## 5. CTE with WITH: name your steps

The same logic, readable as a pipeline:

![A query built from named CTE steps](/lessons/subqueries-and-ctes/cte-pipeline.svg)

```sql
WITH per_learner AS (
  SELECT learner_id, COUNT(*) AS courses
  FROM enrollments
  GROUP BY learner_id
),
committed AS (
  SELECT * FROM per_learner WHERE courses >= 3
)
SELECT AVG(courses) AS avg_courses_per_committed_learner
FROM committed;
```

- Each CTE can use the ones above it.
- Write and test step by step: run `SELECT * FROM per_learner` first, then add the next step.
- A CTE can be referenced several times (for example a monthly table joined to itself).

## 6. Month-over-month with a CTE

```sql
WITH monthly AS (
  SELECT track, DATE_TRUNC('month', enrolled_at)::date AS month, SUM(paid_amount) AS revenue
  FROM enrollments
  GROUP BY 1, 2
)
SELECT track, month, revenue,
       LAG(revenue) OVER (PARTITION BY track ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (PARTITION BY track ORDER BY month))
             / NULLIF(LAG(revenue) OVER (PARTITION BY track ORDER BY month), 0), 1) AS mom_pct
FROM monthly;
```

`LAG` is a window function (next topic): it reads the previous row of the same track. The first month has no previous value, so it is NULL.

## 7. Top-N per group

"Top 2 courses by revenue in each track": rank inside each group in a CTE, then filter.

![Top-N per group with ROW_NUMBER](/lessons/subqueries-and-ctes/top-n-per-group.svg)

```sql
WITH course_rev AS (
  SELECT track, course_id, SUM(paid_amount) AS revenue
  FROM enrollments GROUP BY track, course_id
),
ranked AS (
  SELECT *, DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS rnk
  FROM course_rev
)
SELECT track, course_id, revenue
FROM ranked
WHERE rnk <= 2;
```

You cannot filter a window function in WHERE of the same query (it is computed after WHERE), which is why the CTE is needed. Choose `ROW_NUMBER` (exactly N rows), `RANK` or `DENSE_RANK` (keep ties) according to the statement.

## 8. Recursive CTE: hierarchies and chains

```sql
WITH RECURSIVE chain AS (
  SELECT rider_id, name, invited_by, 0 AS depth      -- anchor: the roots
  FROM riders WHERE invited_by IS NULL
  UNION ALL
  SELECT r.rider_id, r.name, r.invited_by, c.depth + 1 -- step: children of the previous level
  FROM riders r JOIN chain c ON r.invited_by = c.rider_id
)
SELECT * FROM chain ORDER BY depth, rider_id;
```

The anchor runs once; the recursive part repeats until it returns no new rows.

## Checklist

- Comparing to an aggregate? Scalar subquery or CTE, never an aggregate in WHERE.
- "Per group" comparison? Correlate on the group key (or use a window function).
- "Never / no record"? NOT EXISTS.
- Two levels of aggregation? Derived table or CTE.
- Filtering on a rank? Compute it in a CTE, filter outside.
