## Approach

1. Reduce purchases to one row per buyer first (`DISTINCT user_id`).
2. LEFT JOIN users to it so every user and every channel stays.
3. `COUNT(*)` = users, `COUNT(b.user_id)` = buyers.

## Reference query

```sql
WITH b AS (
    SELECT DISTINCT user_id FROM events WHERE event = 'purchase'
)
SELECT u.channel,
       COUNT(*)                                          AS users,
       COUNT(b.user_id)                                  AS buyers,
       ROUND(COUNT(b.user_id) * 100.0 / COUNT(*), 1)     AS conversion
FROM users u
LEFT JOIN b ON b.user_id = u.user_id
GROUP BY u.channel
ORDER BY conversion DESC, u.channel;
```

## Common mistakes

- an inner join drops the channel without buyers
- joins purchase events directly: a user who bought twice counts twice
- divides by users who visited instead of all users of the channel

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
