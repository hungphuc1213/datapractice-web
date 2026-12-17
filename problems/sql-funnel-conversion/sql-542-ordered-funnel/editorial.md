## Approach

1. Pivot the events to one row per user with the first time of each step (`MIN(...) FILTER`).
2. A comparison with NULL is not true, so a user who never reached a step is excluded automatically.
3. Chain the conditions: carted requires viewed's condition too.

## Reference query

```sql
WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)
        SELECT
            COUNT(t1)                                                    AS visited,
            COUNT(*) FILTER (WHERE t2 >= t1)                             AS viewed,
            COUNT(*) FILTER (WHERE t2 >= t1 AND t3 >= t2)                AS carted
        FROM f;
```

## Common mistakes

- counts every user with the event, ignoring the order
- checks the cart against the visit instead of the view
- uses the last time of each event (MAX)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
