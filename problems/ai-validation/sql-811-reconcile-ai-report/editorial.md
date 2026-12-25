## Approach

1. A reconciliation must look in both directions: FULL JOIN keeps unmatched rows of each side.
2. Test the missing sides first in the CASE.
3. Then compare the difference with the tolerance.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Check the revenue in ai_report against the orders table, per channel.
List the channels that exist on one side only as well: missing in the report, or not in the source.
```

## Reference query

```sql
WITH s AS (
    SELECT channel, SUM(amount) AS source_revenue
    FROM orders
    WHERE status = 'completed'
    GROUP BY channel
)
SELECT COALESCE(s.channel, r.channel) AS channel, s.source_revenue, r.reported_revenue,
       CASE WHEN r.channel IS NULL THEN 'missing in report'
            WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.reported_revenue - s.source_revenue) <= 0.01 * s.source_revenue THEN 'match'
            ELSE 'mismatch' END AS status
FROM s
FULL JOIN ai_report r ON r.channel = s.channel
ORDER BY channel;
```

## Common mistakes

- starts from the report, so a channel the report forgot is never checked
- includes cancelled orders in the source

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
