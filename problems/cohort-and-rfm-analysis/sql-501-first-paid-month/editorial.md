## Approach

1. Keep valid purchases only: `payment_status = 'paid'`, a known learner, and `amount > 0` (free promo codes and chargebacks are not purchases).
2. Group by learner and take the earliest date: `MIN(purchased_at)`.
3. Format the cohort month as text with `TO_CHAR(MIN(purchased_at), 'YYYY-MM')`.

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
)

SELECT
    learner_id,
    MIN(purchased_at)                     AS first_paid_date,
    TO_CHAR(MIN(purchased_at), 'YYYY-MM') AS cohort_month
FROM valid_purchases
GROUP BY learner_id;
```

## Common mistakes

- Uses amount >= 0 → a free promo code counts as the first purchase
- Does not drop NULL learner_id → an extra row for gift-code redemptions
- Forgets payment_status = 'paid' → a refunded / failed payment made earlier becomes the first purchase

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
