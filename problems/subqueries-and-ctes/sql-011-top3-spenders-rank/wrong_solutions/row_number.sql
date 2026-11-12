-- Expected verdict: WA
-- Bug: ROW_NUMBER -> tied users are cut off
WITH user_spending AS (
    SELECT user_id, SUM(amount) AS total_spent FROM transactions
    WHERE status = 'success' AND user_id IS NOT NULL GROUP BY user_id
),
ranked_users AS (
    SELECT us.user_id, u.full_name, us.total_spent,
           ROW_NUMBER() OVER (ORDER BY us.total_spent DESC, us.user_id) AS spending_rank
    FROM user_spending us INNER JOIN users u ON us.user_id = u.user_id
)
SELECT * FROM ranked_users WHERE spending_rank <= 3;
