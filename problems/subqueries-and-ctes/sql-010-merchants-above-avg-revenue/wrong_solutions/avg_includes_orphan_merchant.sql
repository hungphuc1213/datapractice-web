-- Expected verdict: WA
-- Bug: Average computed from transactions without joining merchants -> unknown merchants skew the average
WITH merchant_revenue AS (
    SELECT m.merchant_id, m.merchant_name, SUM(t.amount) AS revenue
    FROM transactions t INNER JOIN merchants m ON t.merchant_id = m.merchant_id
    WHERE t.status = 'success'
    GROUP BY m.merchant_id, m.merchant_name
)
SELECT merchant_id, merchant_name, revenue FROM merchant_revenue
WHERE revenue > (
    SELECT AVG(rev) FROM (
        SELECT merchant_id, SUM(amount) AS rev FROM transactions WHERE status = 'success' GROUP BY merchant_id
    ) x
);
