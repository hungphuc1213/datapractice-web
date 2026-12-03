## Approach

1. Clean purchases first; the snapshot must also be computed from the **cleaned** data (a later failed purchase must not move it).
2. Snapshot = `MAX(purchased_at) + 1`, attached to every row with `CROSS JOIN`.
3. Per learner: recency = snapshot - last purchase, frequency = `COUNT(DISTINCT purchase_id)` (two purchases on the same day are two purchases), monetary = total amount.

## Reference query

```sql
WITH valid_purchases AS (
    SELECT
        purchase_id,
        learner_id,
        purchased_at,
        amount
    FROM purchases
    WHERE payment_status = 'paid'
      AND learner_id IS NOT NULL
      AND amount > 0
),

snapshot AS (
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_purchases
)

SELECT
    v.learner_id,
    s.snapshot_date - MAX(v.purchased_at) AS recency_days,   -- DATE - DATE = INTEGER days
    COUNT(DISTINCT v.purchase_id)         AS frequency,
    SUM(v.amount)                         AS monetary
FROM valid_purchases v
CROSS JOIN snapshot s
GROUP BY v.learner_id, s.snapshot_date;
```

## Common mistakes

- Frequency = COUNT(DISTINCT purchased_at) → two purchases on the same day count once
- Snapshot_date = MAX(purchased_at) of the raw table + 1 → a later failed / gift row shifts recency
- Snapshot_date = MAX(purchased_at) (forgets + 1 day) → recency off by one

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
