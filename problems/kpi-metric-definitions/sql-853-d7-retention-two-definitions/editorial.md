## Approach

1. One row per user with two boolean flags (BOOL_OR over the user's activity).
2. `date + 7` adds days to a DATE in PostgreSQL.
3. Then aggregate the flags per install day.

## Reference query

```sql
WITH flags AS (
    SELECT
        i.user_id,
        i.install_date,
        BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
        BOOL_OR(a.active_date BETWEEN i.install_date + 1 AND i.install_date + 7) AS within7
    FROM installs i
    LEFT JOIN activity a ON a.user_id = i.user_id
    GROUP BY i.user_id, i.install_date
)
SELECT
    install_date,
    COUNT(*) AS installs,
    ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
    ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
FROM flags
GROUP BY install_date
ORDER BY install_date;
```

## Common mistakes

- `within` starts at day 0, so everyone is retained
- `exact` uses day 7 or later

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
