## Approach

1. Clean purchases, compute the snapshot and the raw R, F, M values per learner (as in sql-504).
2. Score with `NTILE(5)` and deterministic tie-breakers: recency DESC + learner_id; frequency ASC, then monetary ASC, then learner_id; monetary ASC + learner_id.
3. Concatenate the scores as text into `rfm_code` and sort by code descending, then learner.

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
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- day after the latest valid purchase
    FROM valid_purchases
),

rfm_raw AS (
    SELECT
        v.learner_id,
        s.snapshot_date - MAX(v.purchased_at) AS recency_days,
        COUNT(DISTINCT v.purchase_id)         AS frequency,
        SUM(v.amount)                         AS monetary
    FROM valid_purchases v
    CROSS JOIN snapshot s
    GROUP BY v.learner_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        learner_id,
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC, learner_id ASC)           AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, monetary ASC, learner_id ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, learner_id ASC)                AS m_score
    FROM rfm_raw
)

SELECT
    learner_id,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score
ORDER BY rfm_code DESC, learner_id ASC;
```

## Common mistakes

- F_score ties broken by learner_id only (skips monetary ASC) → different scores for equal frequency
- Cleaning misses amount > 0 → promo codes / chargebacks change F, M and the snapshot
- R_score ordered by recency_days ASC → the most recent learners get 1 instead of 5

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
