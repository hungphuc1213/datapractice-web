## Approach

1. Build monthly activity and each learner's cohort as in the previous problems, then compute `month_number`.
2. Pivot months 0–3 into columns with conditional counts: `COUNT(*) FILTER (WHERE month_number = 1)` and so on. Month 0 is the cohort size.
3. Divide by the cohort size with `100.0` to avoid integer division and round to 2 decimals. Counting with FILTER returns 0, never NULL, for an empty month.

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
),

activity AS (
    SELECT
        a.learner_id,
        c.cohort_start,
        CAST(
            (EXTRACT(YEAR FROM a.activity_start) - EXTRACT(YEAR FROM c.cohort_start)) * 12
          + (EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start))
        AS INTEGER) AS month_number
    FROM monthly_activity a
    INNER JOIN cohort c
        ON a.learner_id = c.learner_id
),

cohort_counts AS (
    SELECT
        cohort_start,
        COUNT(*) FILTER (WHERE month_number = 0) AS cohort_size,
        COUNT(*) FILTER (WHERE month_number = 1) AS active_m1,
        COUNT(*) FILTER (WHERE month_number = 2) AS active_m2,
        COUNT(*) FILTER (WHERE month_number = 3) AS active_m3
    FROM activity
    GROUP BY cohort_start
)

SELECT
    TO_CHAR(cohort_start, 'YYYY-MM')            AS cohort_month,
    cohort_size,
    ROUND(cohort_size * 100.0 / cohort_size, 2) AS m0_pct,
    ROUND(active_m1 * 100.0 / cohort_size, 2)   AS m1_pct,
    ROUND(active_m2 * 100.0 / cohort_size, 2)   AS m2_pct,
    ROUND(active_m3 * 100.0 / cohort_size, 2)   AS m3_pct
FROM cohort_counts
ORDER BY cohort_month;
```

## Common mistakes

- Active * 100 / cohort_size with integers → percentages are truncated (33 instead of 33.33)
- Month_number = month - month only → Dec → Jan activity is lost / misplaced
- Pivots a long retention table with MAX(CASE ...) → NULL instead of 0.00 when nobody was active

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
