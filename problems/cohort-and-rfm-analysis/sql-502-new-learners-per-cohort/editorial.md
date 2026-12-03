## Approach

1. Same cleaning as before (paid, known learner, amount > 0).
2. Find each learner's first paid date, one row per learner.
3. Group those first dates by month and count learners: each learner is counted once, in the month they became a paying learner.
4. Counting purchases, or learners active in each month, would answer a different question.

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

first_purchase AS (
    SELECT
        learner_id,
        MIN(purchased_at) AS first_paid_date
    FROM valid_purchases
    GROUP BY learner_id
)

SELECT
    TO_CHAR(first_paid_date, 'YYYY-MM') AS cohort_month,
    COUNT(*)                            AS new_learners
FROM first_purchase
GROUP BY TO_CHAR(first_paid_date, 'YYYY-MM')
ORDER BY cohort_month;
```

## Common mistakes

- Counts distinct learners who paid in each month (active, not new learners)
- Counts the purchases made in the first month instead of learners
- Only filters payment_status and NULL learner → promo codes / chargebacks decide the cohort

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
