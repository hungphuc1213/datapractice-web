## Approach

1. Clean purchases, then keep one row per (learner, month) with `SELECT DISTINCT` and `DATE_TRUNC('month', ...)`.
2. The cohort is each learner's first active month: `MIN(activity_start)`.
3. Join activity to the cohort and compute `month_number = (year diff) * 12 + (month diff)`, so December → January gives 1, not -11.

## Reference query

```sql
WITH valid_purchases AS (
    SELECT
        purchase_id,
        learner_id,
        purchased_at,
        amount
    FROM purchases
    WHERE payment_status = 'paid'
      AND learner_id IS NOT NULL
      AND amount > 0
),

monthly_activity AS (
    SELECT DISTINCT
        learner_id,
        CAST(DATE_TRUNC('month', purchased_at) AS DATE) AS activity_start
    FROM valid_purchases
),

cohort AS (
    SELECT
        learner_id,
        MIN(activity_start) AS cohort_start
    FROM monthly_activity
    GROUP BY learner_id
)

SELECT
    a.learner_id,
    TO_CHAR(c.cohort_start, 'YYYY-MM')   AS cohort_month,
    TO_CHAR(a.activity_start, 'YYYY-MM') AS activity_month,
    CAST(
        (EXTRACT(YEAR FROM a.activity_start) - EXTRACT(YEAR FROM c.cohort_start)) * 12
      + (EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start))
    AS INTEGER) AS month_number
FROM monthly_activity a
INNER JOIN cohort c
    ON a.learner_id = c.learner_id;
```

## Common mistakes

- month_number = days since the first purchase / 30 → wrong at month boundaries
- month_number = month - month only → Dec 2025 → Jan 2026 gives -11
- No DISTINCT → one row per purchase instead of one row per active month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
