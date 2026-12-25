## Approach

1. A ratio must be recomputed from its parts, never averaged.
2. UNION ALL adds the Total from summed sessions and orders.
3. Traffic moved to mobile, which converts less: a mix effect (Simpson's paradox).

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Compare conversion before and after for each device and add a Total row.
The Total row is the sum of orders divided by the sum of sessions, never the average of the device rates.
```

## Reference query

```sql
WITH s AS (
    SELECT device, period, SUM(sessions) AS sessions, SUM(orders) AS orders FROM funnel GROUP BY device, period
    UNION ALL
    SELECT 'Total', period, SUM(sessions), SUM(orders) FROM funnel GROUP BY period
),
r AS (
    SELECT device,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'before') AS b,
           MAX(orders * 100.0 / sessions) FILTER (WHERE period = 'after') AS a
    FROM s
    GROUP BY device
)
SELECT device, ROUND(b, 2) AS cr_before, ROUND(a, 2) AS cr_after, ROUND(a - b, 2) AS change_pp
FROM r
ORDER BY (device = 'Total'), device;
```

## Common mistakes

- averages the two device rates for the Total row
- swaps before and after in the change

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
