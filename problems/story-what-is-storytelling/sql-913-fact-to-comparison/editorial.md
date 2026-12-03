## Approach

1. Pivot the two weeks with SUM(...) FILTER, using MIN / MAX of week_start to tell them apart.
2. Compute the change against the earlier week (the baseline), multiply by 100.0 to avoid integer division.

## Reference query

```sql
WITH w AS (
    SELECT store,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MAX(week_start) FROM store_weekly)) AS this_week,
           SUM(revenue) FILTER (WHERE week_start = (SELECT MIN(week_start) FROM store_weekly)) AS last_week
    FROM store_weekly
    GROUP BY store
)
SELECT store, this_week, last_week, ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct
FROM w
ORDER BY change_pct DESC, store;
```

## Common mistakes

- divides the change by this week instead of last week
- sorts by this week's revenue instead of the change

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
