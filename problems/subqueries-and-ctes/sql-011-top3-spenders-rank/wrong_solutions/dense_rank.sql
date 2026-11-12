-- Expected verdict: WA
-- Bug: DENSE_RANK -> too many users at rank 3 when there is a tie above
WITH user_spending AS (
    SELECT user_id, SUM(amount) AS total_spent FROM transactions
    WHERE status = 'success' AND user_id IS NOT NULL GROUP BY user_id
),
ranked_users AS (
    SELECT us.user_id, u.full_name, us.total_spent,
           DENSE_RANK() OVER (ORDER BY us.total_spent DESC) AS spending_rank
    FROM user_spending us INNER JOIN users u ON us.user_id = u.user_id
)
SELECT * FROM ranked_users WHERE spending_rank <= 3;
