## Approach

1. Reuse the RFM scoring of sql-507.
2. Assign one segment per learner with a `CASE`. Order matters: the first matching rule wins, so Champions is tested before Loyal Learners, and Loyal Learners before At Risk.
3. To list **all 7** segments, even empty ones, build the segment list with `VALUES (...)` and `LEFT JOIN` the learners onto it.
4. Count with `COUNT(s.learner_id)` (0 for empty segments; `COUNT(*)` would give 1) and wrap the sum in `COALESCE(..., 0)`.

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
),

learner_segment AS (
    SELECT
        learner_id,
        monetary,
        CASE
            WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
            WHEN f_score >= 4                                   THEN 'Loyal Learners'
            WHEN r_score >= 4 AND f_score BETWEEN 2 AND 3       THEN 'Potential Loyalist'
            WHEN r_score >= 4 AND f_score = 1                   THEN 'New Learners'
            WHEN r_score <= 2 AND f_score >= 3                  THEN 'At Risk'
            WHEN r_score <= 2 AND f_score <= 2                  THEN 'Lost'
            ELSE 'Need Attention'
        END AS segment
    FROM rfm_score
),

segment_list (segment) AS (
    VALUES ('Champions'), ('Loyal Learners'), ('Potential Loyalist'), ('New Learners'),
           ('At Risk'), ('Lost'), ('Need Attention')
)

SELECT
    l.segment,
    COUNT(s.learner_id)          AS learner_count,
    COALESCE(SUM(s.monetary), 0) AS total_monetary
FROM segment_list l
LEFT JOIN learner_segment s
    ON s.segment = l.segment
GROUP BY l.segment
ORDER BY learner_count DESC, l.segment ASC;
```

## Common mistakes

- Checks At Risk before Loyal Learners → learners with r <= 2 and f >= 4 land in the wrong segment
- COUNT(*) after the LEFT JOIN → empty segments show learner_count = 1
- Groups the scored learners directly → segments with 0 learners are missing

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
