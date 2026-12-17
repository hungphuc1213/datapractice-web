## Approach

1. `LAG(opened_at)` per player gives the previous open; the difference is an INTERVAL.
2. Flag 1 when there is no previous open (NULL) or the gap is more than 30 minutes; a CASE whose test is NULL goes to ELSE.
3. The number of sessions is the sum of the flags.

## Reference query

```sql
WITH f AS (
    SELECT player_id, opened_at,
           CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) <= INTERVAL '30 minutes'
                THEN 0 ELSE 1 END AS new_session
    FROM app_opens
)
SELECT player_id,
       SUM(new_session)                                  AS sessions,
       COUNT(*)                                          AS opens,
       ROUND(COUNT(*)::numeric / SUM(new_session), 2)    AS avg_opens_per_session
FROM f
GROUP BY player_id
ORDER BY player_id;
```

## Common mistakes

- `< 30 minutes`: a gap of exactly 30 minutes starts a new session
- LAG without PARTITION BY compares with another player's open
- the first open (LAG is NULL) does not start a session

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
