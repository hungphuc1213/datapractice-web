## Approach

1. A sliding window needs `RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW`.
2. Partition by card, order by time.
3. Filter the count in an outer query, then group by card.

## Reference query

```sql
WITH w AS (SELECT *, COUNT(*) OVER (PARTITION BY card_id ORDER BY paid_at RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW) AS n FROM card_payments )
SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount
FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
```

## Common mistakes

- ignores the declined attempts
- uses fixed 10-minute blocks, so an attack across two blocks escapes

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
