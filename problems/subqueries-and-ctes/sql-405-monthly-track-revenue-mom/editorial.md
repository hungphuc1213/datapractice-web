## Approach

1. CTE `paid_enrollments`: keep paid rows and convert the date to its month with `DATE_TRUNC('month', ...)`.
2. Build a complete calendar with `generate_series(min_month, max_month, INTERVAL '1 month')` and cross join it with the tracks, so months without sales still exist (revenue 0).
3. Aggregate revenue per (track, month) with a LEFT JOIN and `COALESCE(SUM(...), 0)`.
4. `LAG(revenue) OVER (PARTITION BY track ORDER BY month_start)` gives the previous month of the same track; subtract to get the month-over-month change.

## Reference query

```sql
WITH paid_enrollments AS (
    SELECT
        track,
        DATE_TRUNC('month', enrolled_on)::date AS month_start,
        paid_amount
    FROM enrollments
    WHERE status = 'paid'
),

calendar AS (
    SELECT gs::date AS month_start
    FROM generate_series(
        (SELECT MIN(month_start) FROM paid_enrollments),
        (SELECT MAX(month_start) FROM paid_enrollments),
        INTERVAL '1 month'
    ) AS gs
),

tracks AS (
    SELECT DISTINCT track
    FROM paid_enrollments
),

monthly_revenue AS (
    SELECT
        t.track,
        cal.month_start,
        COALESCE(SUM(pe.paid_amount), 0) AS revenue
    FROM tracks t
    CROSS JOIN calendar cal
    LEFT JOIN paid_enrollments pe
        ON pe.track = t.track
       AND pe.month_start = cal.month_start
    GROUP BY t.track, cal.month_start
),

with_prev AS (
    SELECT
        track,
        month_start,
        revenue,
        LAG(revenue) OVER (PARTITION BY track ORDER BY month_start) AS prev_month_revenue
    FROM monthly_revenue
)

SELECT
    track,
    TO_CHAR(month_start, 'YYYY-MM') AS month,
    revenue,
    prev_month_revenue,
    revenue - prev_month_revenue AS mom_change
FROM with_prev
ORDER BY track, month;
```

## Common mistakes

- Forgets status = 'paid' → refunded enrollments are counted as revenue
- LAG without PARTITION BY track → the first month of a track takes the last month of the previous track
- No calendar → months without sales are missing and LAG compares with an older month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
