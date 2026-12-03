## Approach

1. Unpivot the three dimensions into (dimension, value) rows with UNION ALL.
2. Sum each week with FILTER, then subtract.
3. Sort by the absolute change: a big % drop on a tiny segment matters less than a moderate drop on a big one.

## Reference query

```sql
WITH unpivoted AS (
    SELECT week, 'region' AS dimension, region AS value, revenue FROM weekly_sales
    UNION ALL SELECT week, 'channel', channel, revenue FROM weekly_sales
    UNION ALL SELECT week, 'category', category, revenue FROM weekly_sales
),
agg AS (
    SELECT dimension, value,
           SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
           SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week
    FROM unpivoted
    GROUP BY dimension, value
)
SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change,
       ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
FROM agg
ORDER BY change, dimension, value
LIMIT 3;
```

## Common mistakes

- ranks by % change instead of the đồng change
- only looks at the region dimension

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
