## Approach

1. Gaps & islands trick: within a run of consecutive days, `day − ROW_NUMBER()` is constant; it changes after every gap.
2. Group by that key to get one row per run (start, length).
3. Pick the longest run per player with ROW_NUMBER ordered by length desc, start asc.

## Reference query

```sql
WITH g AS (
    SELECT player_id, login_day,
           login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp
    FROM logins
), runs AS (
    SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days
    FROM g
    GROUP BY player_id, grp
), best AS (
    SELECT player_id, run_start, run_days,
           ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start) AS rn,
           SUM(run_days) OVER (PARTITION BY player_id) AS active_days
    FROM runs
)
SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start
FROM best
WHERE rn = 1
ORDER BY player_id;
```

## Common mistakes

- reports the number of login days, not the longest run
- on equal length keeps the latest run instead of the earliest
- lag test `<= 2 days` merges runs separated by one missing day

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
