## Approach

1. Daily distinct users in one CTE, monthly distinct users in another.
2. Average the daily values per month and join the MAU.

## Reference query

```sql
WITH daily AS (
    SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(DISTINCT user_id) AS dau
    FROM events
    GROUP BY 1, 2
),
monthly AS (
    SELECT DATE_TRUNC('month', event_date)::date AS month, COUNT(DISTINCT user_id) AS mau
    FROM events
    GROUP BY 1
)
SELECT d.month, ROUND(AVG(d.dau), 2) AS avg_dau, m.mau, ROUND(AVG(d.dau) * 100 / m.mau, 2) AS stickiness
FROM daily d
JOIN monthly m USING (month)
GROUP BY d.month, m.mau
ORDER BY d.month;
```

## Common mistakes

- DAU counts events, not distinct users
- MAU sums the daily users (a user active on 5 days counts 5 times)

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
