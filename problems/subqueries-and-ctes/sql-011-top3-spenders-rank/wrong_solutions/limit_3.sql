-- Expected verdict: WA
-- Bug: ORDER BY ... LIMIT 3 -> users tied at rank 3 are cut off
WITH user_spending AS (
    SELECT user_id, SUM(amount) AS total_spent FROM transactions
    WHERE status = 'success' AND user_id IS NOT NULL GROUP BY user_id
)
SELECT us.user_id, u.full_name, us.total_spent,
       RANK() OVER (ORDER BY us.total_spent DESC) AS spending_rank
FROM user_spending us INNER JOIN users u ON us.user_id = u.user_id
ORDER BY us.total_spent DESC
LIMIT 3;
