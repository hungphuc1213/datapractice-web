## Approach

1. A CASE stops at the first true condition: order is part of the policy.
2. Write the automatic route with both conditions.
3. Test the boundaries: confidence exactly 0.90 and amount exactly at the limit.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Split the refund requests into auto, review and manual with routing_rules, and give the error rate.
From review_amount upwards a person always decides, even at high confidence. Below review_min the route is always manual.
```

## Reference query

```sql
WITH r AS (
    SELECT CASE WHEN d.confidence < p.review_min THEN 'manual'
                WHEN d.confidence >= p.auto_min AND d.amount < p.review_amount THEN 'auto'
                ELSE 'review' END AS route,
           d.amount, d.is_correct
    FROM ai_decisions d
    CROSS JOIN routing_rules p
)
SELECT route, COUNT(*) AS cases, SUM(amount) AS amount,
       ROUND(COUNT(*) FILTER (WHERE NOT is_correct) * 100.0 / COUNT(*), 2) AS error_rate
FROM r
GROUP BY route
ORDER BY route;
```

## Common mistakes

- tests confidence before the amount, so large refunds are approved automatically
- uses > at the limits

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
