## Approach

1. Deduplicate to one row per user and event first.
2. Join each step to the next step (`step_no + 1`), then LEFT JOIN the users of the current step and, **for the same user**, the next step.
3. A window `MAX(dr) OVER ()` finds the highest rate to flag.

## Reference query

```sql
WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
), ue AS (
            SELECT DISTINCT user_id, event FROM events
        ), c AS (
            SELECT s.step_no, s.step,
                   COUNT(cur.user_id) AS users,
                   COUNT(nxt.user_id) AS reached_next
            FROM steps s
            JOIN steps n       ON n.step_no = s.step_no + 1
            LEFT JOIN ue cur   ON cur.event = s.step
            LEFT JOIN ue nxt   ON nxt.event = n.step AND nxt.user_id = cur.user_id
            GROUP BY s.step_no, s.step
        ), r AS (
            SELECT *, users - reached_next AS dropped,
                   (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr
            FROM c
        )
        SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate,
               CASE WHEN dr = MAX(dr) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
        FROM r
        ORDER BY step_no;
```

## Common mistakes

- reached_next counts every user of the next step, not only users of this step
- counts events, not distinct users
- flags the step with the most dropped users, not the highest rate

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
