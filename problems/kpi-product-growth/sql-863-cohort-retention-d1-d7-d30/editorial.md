## Approach

1. Flag each user for day 1, 7 and 30 with BOOL_OR.
2. LEFT JOIN keeps users who never came back (their flags are NULL, not counted).
3. Group by the sign-up month.

## Reference query

```sql
WITH f AS (
    SELECT s.user_id, DATE_TRUNC('month', s.signup_date)::date AS cohort_month,
           BOOL_OR(a.active_date = s.signup_date + 1) AS r1,
           BOOL_OR(a.active_date = s.signup_date + 7) AS r7,
           BOOL_OR(a.active_date = s.signup_date + 30) AS r30
    FROM signups s
    LEFT JOIN activity a ON a.user_id = s.user_id
    GROUP BY s.user_id, s.signup_date
)
SELECT cohort_month, COUNT(*) AS users,
       ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
       ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7,
       ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
FROM f
GROUP BY cohort_month
ORDER BY cohort_month;
```

## Common mistakes

- d30 counts any activity within 30 days
- cohort by activity month instead of sign-up month

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
