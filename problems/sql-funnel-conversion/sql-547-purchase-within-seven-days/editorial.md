## Approach

1. `signup_date + 7` is a DATE (midnight of day 8); comparing the TIMESTAMP with `<` keeps the whole 7th day.
2. Build the set of converted users first (DISTINCT), then LEFT JOIN all users to it.
3. `DATE_TRUNC('week', …)` returns the Monday of the week.

## Reference query

```sql
WITH conv AS (
    SELECT DISTINCT u.user_id
    FROM users u
    JOIN events e ON e.user_id = u.user_id
                 AND e.event = 'purchase'
                 AND e.event_time < u.signup_date + 7
)
SELECT DATE_TRUNC('week', u.signup_date)::date              AS signup_week,
       COUNT(*)                                             AS signups,
       COUNT(c.user_id)                                     AS converted,
       ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1)        AS conversion_7d
FROM users u
LEFT JOIN conv c ON c.user_id = u.user_id
GROUP BY 1
ORDER BY 1;
```

## Common mistakes

- `<= signup_date + 7` also counts purchases on day 8
- counts any purchase, whenever it happened
- cohorts by month instead of by week

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
