-- Expected verdict: WA
-- Bug: Compares merchant revenue with the average of a single transaction (wrong aggregation level)
WITH merchant_revenue AS (
    SELECT m.merchant_id, m.merchant_name, SUM(t.amount) AS revenue
    FROM transactions t INNER JOIN merchants m ON t.merchant_id = m.merchant_id
    WHERE t.status = 'success'
    GROUP BY m.merchant_id, m.merchant_name
)
SELECT merchant_id, merchant_name, revenue FROM merchant_revenue
WHERE revenue > (SELECT AVG(amount) FROM transactions WHERE status = 'success');
